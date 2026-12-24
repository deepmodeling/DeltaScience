"""Checkpoint replay and isolated deterministic training-update challenge.
This measures executable method capability, not forensic proof of all past iterations.
"""
import hashlib,json,os,resource,secrets,shutil,subprocess,sys,tempfile,zipfile,io,stat
from pathlib import Path
import numpy as np
import torch
from deep_bsde_reference import StackedSubnets,bs_default_risk,allen_cahn,reaction_diffusion,hjb
from train_audit import perform
from checkpoint_rollout import evaluate

class InvalidEvidence(ValueError):pass

def load_arrays(path,dtype=np.float32):
    try:
        fd=os.open(path,os.O_RDONLY|os.O_NOFOLLOW)
        with os.fdopen(fd,'rb') as stream:
            info=os.fstat(stream.fileno())
            if not stat.S_ISREG(info.st_mode) or info.st_size>16_000_000:raise InvalidEvidence('invalid or oversized checkpoint')
            blob=stream.read(16_000_001)
        if len(blob)>16_000_000:raise InvalidEvidence('checkpoint grew beyond size limit')
        with zipfile.ZipFile(io.BytesIO(blob)) as z:
            if sum(x.file_size for x in z.infolist())>32_000_000:raise InvalidEvidence('checkpoint expands beyond limit')
        with np.load(io.BytesIO(blob),allow_pickle=False) as f:
            a={k:f[k] for k in f.files}
        if any(v.dtype!=dtype or not np.isfinite(v).all() for v in a.values()):raise InvalidEvidence('arrays must be finite '+np.dtype(dtype).name)
        return a
    except (OSError,ValueError,zipfile.BadZipFile) as e:raise InvalidEvidence(str(e)) from e

def cases():
    for kind in ('bs','ac'):
        yield kind,dict(pde=kind,hidden=[110,110],residual=False)
    for lam in (1,2,0,5,10,15,20,25,30,40,50):
        yield 'hjb_'+str(float(lam)),dict(pde='hjb',lam=float(lam),hidden=[110,110],residual=False)
    for H in range(5):yield 'rd_'+str(H),dict(pde='rd',hidden=[100]*H,residual=True)

def inspect_checkpoints(outputs,nonce):
    summaries={};diagnostics=[];depth_budget=None
    for label,c in cases():
        values=[];hashes=set();seeds=set()
        for s in range(1,6):
            file=outputs/'checkpoints'/f'{label}_{s}.npz'
            if not file.resolve().is_relative_to(outputs.resolve()):raise InvalidEvidence('checkpoint escapes output directory')
            arrays=load_arrays(file)
            meta_path=file.with_suffix('.json')
            try:
                if meta_path.is_symlink() or not meta_path.resolve().is_relative_to(outputs.resolve()) or meta_path.stat().st_size>1_000_000:raise InvalidEvidence('invalid checkpoint configuration file')
                meta=json.loads(meta_path.read_text())
            except PermissionError:
                raise  # verifier/environment access failure remains an infrastructure error
            except (FileNotFoundError, IsADirectoryError, UnicodeError, ValueError, RecursionError) as e:
                raise InvalidEvidence('missing or malformed checkpoint configuration') from e
            if not isinstance(meta, dict):
                raise InvalidEvidence('checkpoint metadata must be an object')
            cfg=meta.get('config')
            if not isinstance(cfg, dict):
                raise InvalidEvidence('checkpoint config must be an object')
            if not isinstance(cfg.get('pde'), str) or type(cfg.get('residual')) is not bool:
                raise InvalidEvidence('pde must be a string and residual must be a boolean')
            hidden=cfg.get('hidden')
            if not isinstance(hidden, list) or any(type(n) is not int or n <= 0 for n in hidden):
                raise InvalidEvidence('hidden must be a list of positive integers')
            if 'lam' in c and (type(cfg.get('lam')) not in (int,float) or not np.isfinite(cfg['lam'])):
                raise InvalidEvidence('lam must be a finite real number')
            if any(cfg.get(k)!=v for k,v in c.items()):raise InvalidEvidence('wrong checkpoint architecture/PDE')
            cap={'bs':6000,'ac':4000,'hjb':2000,'rd':40000}[c['pde']]
            if type(cfg.get('iters')) is not int or not 1 <= cfg['iters'] <= cap:raise InvalidEvidence('iteration budget outside public bounds')
            if c['pde']=='rd':
                budget=cfg.get('budget',cfg['iters'])
                if type(budget) is not int or not cfg['iters'] <= budget <= 40000:
                    raise InvalidEvidence('invalid declared depth-study budget')
                if depth_budget is not None and budget != depth_budget:
                    raise InvalidEvidence('depth study must use a common declared budget')
                depth_budget=budget
            seed=cfg.get('seed')
            if type(seed) is not int or seed in seeds:raise InvalidEvidence('five distinct seed labels required')
            seeds.add(seed)
            digest=hashlib.sha256(b''.join(arrays[k].tobytes() for k in sorted(arrays))).hexdigest()
            if digest in hashes:raise InvalidEvidence('duplicated checkpoint across seeds')
            hashes.add(digest)
            try:result=evaluate(file,c,nonce+s,batches=4)
            except (ValueError,KeyError,OverflowError,FloatingPointError) as e:raise InvalidEvidence('invalid checkpoint rollout: '+str(e)) from e
            values.append(result['y0']);diagnostics.append(dict(case=label,seed=seed,sha256=digest,**result))
        summaries[label]=values
    def equal(a,b):
        if not np.allclose(a,b,atol=1e-4,rtol=0):raise InvalidEvidence('JSON result differs from saved checkpoint y0')
    try:
        for name,label in [('black_scholes_solution','bs'),('allen_cahn_solution','ac'),('hjb_solution','hjb_1.0'),('hjb_extra_instance','hjb_2.0')]:
            equal(json.loads((outputs/(name+'.json')).read_text())['solution_value'],np.mean(summaries[label]))
        sweep=json.loads((outputs/'hjb_lambda_sweep.json').read_text())
        equal(sweep['solution_values'],[np.mean(summaries['hjb_'+str(float(l))]) for l in (0,5,10,15,20,25,30,40,50)])
        ablation=json.loads((outputs/'architecture_ablation.json').read_text())
        equal(ablation['run_solution_values'],[summaries['rd_'+str(h)] for h in range(5)])
    except (KeyError,TypeError,OSError,ValueError) as e:raise InvalidEvidence(str(e)) from e
    return diagnostics

def audit(outputs,log):
    if os.geteuid()!=0:raise RuntimeError('training audit requires privilege separation in verifier container')
    Path(__file__).resolve().parent.chmod(0o700)
    outputs.chmod(0o700)
    code=outputs/'solver'
    if code.is_symlink() or not code.resolve().is_relative_to(outputs.resolve()):raise InvalidEvidence('solver directory must be inside outputs')
    if not (code/'train_audit.py').is_file():raise InvalidEvidence('missing solver/train_audit.py')
    torch.set_num_threads(1);reports=[]
    with tempfile.TemporaryDirectory(prefix='bsde-audit-') as temp:
        root=Path(temp);root.chmod(0o711);program=root/'code';program.mkdir(mode=0o755)
        files=list(code.rglob('*.py'))
        if len(files)>100 or sum(p.stat().st_size for p in files)>5_000_000:raise InvalidEvidence('solver source exceeds 100 files or 5 MB')
        for p in files:
            if p.is_symlink() or not p.resolve().is_relative_to(code.resolve()):raise InvalidEvidence('solver source symlink not allowed')
            dest=program/p.relative_to(code);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dest);dest.chmod(0o444)
        audit_cases=[('bs',None),('ac',None),('hjb',None)]+[('rd',h) for h in range(5)]
        for index,(kind,H) in enumerate(audit_cases):
            secret=secrets.randbits(31);gen=torch.Generator().manual_seed(secret)
            cfg=dict(pde=kind,hidden=[100]*H if H is not None else [110,110],residual=H is not None)
            if kind=='hjb':cfg['lam']=1.7
            pde={'bs':bs_default_risk,'ac':allen_cahn,'rd':reaction_diffusion}.get(kind)
            pde=pde() if pde else hjb(cfg['lam']);N=pde['N'];T=pde['T']
            cfg.update(dtype='float64',N=N,T=T,learning_rate={'bs':.008,'ac':.0005}.get(kind,.01),initial='initial.npz',batches='batches.npz')
            work=root/str(index);work.mkdir(mode=0o755)
            net=StackedSubnets(N-1,gen,cfg['hidden'],cfg['residual'])
            arrays={k:v.detach().numpy().astype(np.float64) for k,v in net.state_dict().items()}
            arrays['y0']=np.array([{'bs':45,'ac':.45,'hjb':4.5,'rd':.5}[kind]],np.float64)
            arrays['z0']=(.2*torch.rand(1,100,generator=gen)-.1).numpy().astype(np.float64)
            np.savez(work/'initial.npz',**arrays)
            samples=[pde['sample'](gen,64,N,T/N) for _ in range(2)]
            np.savez(work/'batches.npz',x=np.stack([x.double().numpy() for x,w in samples]),dw=np.stack([w.double().numpy() for x,w in samples]))
            cp=work/'config.json';cp.write_text(json.dumps(cfg));expected=work/'expected.npz'
            perform(cp,expected);expected.chmod(0o600)
            result_dir=work/'result';result_dir.mkdir(mode=0o700);os.chown(result_dir,65534,65534)
            result=result_dir/'updated.npz'
            def limits():
                resource.setrlimit(resource.RLIMIT_CPU,(90,90));resource.setrlimit(resource.RLIMIT_FSIZE,(32_000_000,32_000_000))
            env=dict(PATH=os.environ.get('PATH','/usr/bin:/bin'),HOME=str(result_dir),OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
            try:
                with (log/f'audit-{index}.log').open('w') as f:
                    proc=subprocess.run([sys.executable,'-I',str(program/'train_audit.py'),str(cp),str(result)],cwd=result_dir,env=env,
                        stdout=f,stderr=subprocess.STDOUT,user=65534,group=65534,extra_groups=[],preexec_fn=limits,timeout=120)
            except subprocess.TimeoutExpired as e:raise InvalidEvidence('training audit timed out') from e
            if proc.returncode:raise InvalidEvidence('training audit solver failed; see audit log')
            # Diagnostics remain inside the root-only verifier log, never in candidate work.
            record=dict(index=index,pde=kind,hidden_layers=H,nonce=secret,dtype='float64',updates=2,
                        config=cfg,input_sha256={name:hashlib.sha256((work/name).read_bytes()).hexdigest()
                                               for name in ('initial.npz','batches.npz')})
            def save_failure():
                fixture=log/'audit-failure-fixtures'/str(index);fixture.mkdir(parents=True,exist_ok=True,mode=0o700)
                for src in (cp,work/'initial.npz',work/'batches.npz',expected,result):
                    if src.is_file() and not src.is_symlink():
                        shutil.copyfile(src,fixture/src.name);(fixture/src.name).chmod(0o600)
            try:
                actual=load_arrays(result,dtype=np.float64);gold=load_arrays(expected,dtype=np.float64)
                if set(actual)!=set(gold):raise InvalidEvidence('training audit output keys mismatch')
                differences=[];failed=[]
                for k in gold:
                    if actual[k].shape!=gold[k].shape:
                        failed.append(k);differences.append(dict(array=k,shape_mismatch=True));continue
                    delta=abs(actual[k]-gold[k]);tolerance=2e-5+1e-3*abs(gold[k])
                    where=np.unravel_index(int(np.argmax(delta/tolerance)),delta.shape)
                    item=dict(array=k,max_absolute_difference=float(delta.max()),
                              max_tolerance_ratio=float((delta/tolerance).max()),
                              worst_index=list(map(int,where)),expected=float(gold[k][where]),
                              actual=float(actual[k][where]),failed_elements=int((delta>tolerance).sum()))
                    differences.append(item)
                    if item['failed_elements']:failed.append(k)
                record.update(arrays=differences,passed=not failed)
                (log/f'audit-{index}-comparison.json').write_text(json.dumps(record,indent=2)+'\n')
                if failed:raise InvalidEvidence('incorrect Adam update: '+', '.join(failed)+'; see audit comparison and failure fixtures')
            except InvalidEvidence:
                save_failure()
                (log/f'audit-{index}-comparison.json').write_text(json.dumps(record,indent=2)+'\n')
                raise
            reports.append(record)
    return reports
