#!/usr/bin/env python3
"""Verify the bundled scoring assets and grade a submitted artifact directory."""
from pathlib import Path
import datetime, hashlib, json, math, os, subprocess, sys, time

def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1048576), b''): h.update(chunk)
    return h.hexdigest()

def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + '\n')

def verify(root, manifest):
    for row in manifest:
        p = root / row['path']
        if p.is_symlink() or not p.is_file(): raise RuntimeError('Missing/nonregular frozen payload: ' + row['path'])
        if p.stat().st_size != row['bytes'] or sha(p) != row['sha256']: raise RuntimeError('Frozen payload mismatch: ' + row['path'])

def run(argv, cwd, env, logs, timeout):
    start = time.time()
    rec = {'argv': argv, 'cwd': str(cwd), 'started_utc': datetime.datetime.now(datetime.timezone.utc).isoformat()}
    with (logs/'source.stdout').open('w') as so, (logs/'source.stderr').open('w') as se:
        try: rec['returncode'] = subprocess.run(argv, cwd=cwd, env=env, stdout=so, stderr=se, timeout=timeout).returncode
        except subprocess.TimeoutExpired: rec.update(timed_out=True, returncode=None)
    rec.update(elapsed_seconds=time.time()-start, ended_utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
    return rec

def json_result(text):
    decoder = json.JSONDecoder()
    for i, c in enumerate(text):
        if c != '{': continue
        try: obj, end = decoder.raw_decode(text[i:])
        except ValueError: continue
        if isinstance(obj,dict) and not text[i+end:].strip(): return obj
    raise RuntimeError('Scorer did not emit a complete terminal JSON object')

def main():
    here=Path(__file__).resolve().parent; mode=sys.argv[1]
    if mode!='grade': raise ValueError('Expected grade mode')
    cfg=json.loads((here/'adapter.json').read_text())
    logbase=Path(os.environ.get('BIOIQ_LOG_BASE','/logs/verifier'))
    logs=logbase/'bioiq-adapter'; logs.mkdir(parents=True,exist_ok=True)
    reward_path=logbase/'reward.txt'
    if mode=='grade' and reward_path.exists(): reward_path.unlink()
    rec={'qid':cfg['qid'],'mode':mode}
    try:
        payload=here/'payload'; workspace=Path(os.environ.get('BIOIQ_WORKSPACE','/workspace')).absolute()
        output=workspace/cfg['output_name']
        # Some runners mount tests/ over the image. Reassemble in private scratch space in that case.
        relative = 'private/reference_outputs_v2/relative_views.tsv.gz'
        if not (payload / relative).exists():
            import tempfile, shutil
            scratch = tempfile.TemporaryDirectory(prefix='scoring-')
            target = Path(scratch.name) / 'payload'
            shutil.copytree(payload, target, ignore=shutil.ignore_patterns('*.part1', '*.part2'))
            with (target / relative).open('xb') as dest:
                for suffix in ('.part1', '.part2'):
                    with (payload / (relative + suffix)).open('rb') as source:
                        shutil.copyfileobj(source, dest)
            payload = target
        verify(payload,cfg['payload_files'])
        fields={'private':str(payload/'private'),'root':str(payload),'public':str(payload/'public'),'output':str(output),'python':sys.executable}
        argv=[s.format_map(fields) for s in cfg['grade_argv']]
        env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',PYTHONHASHSEED='0'); env.update(cfg.get('env',{}))
        rec.update(run(argv,payload,env,logs,cfg['timeout_sec']))
        if rec['returncode'] not in cfg['domain_returncodes']: raise RuntimeError('Scorer infrastructure failure; see original logs')
        result=json_result((logs/'source.stdout').read_text()); save(logs/'source_result.json',result)
        reward=result[cfg['reward_field']]
        if cfg.get('boolean_reward'):
            if not isinstance(reward,bool): raise RuntimeError('Expected a strict Boolean pass result')
            reward=int(reward)
        if isinstance(reward,bool) or not isinstance(reward,(int,float)) or not math.isfinite(reward) or reward not in (0,1): raise RuntimeError('Expected binary completion reward, not diagnostic partial credit')
        if reward==1 and rec['returncode']!=0: raise RuntimeError('Acceptance with a failing scorer status')
        rec['source_scientific_reward']=reward
        if cfg.get('completion_contract'):
            from completion_guard import check_completion
            rec['completion_checks']=check_completion(output,cfg['completion_contract'])
            if not rec['completion_checks']['passed']: reward=0
        rec.update(status='accepted' if reward==1 else 'rejected',reward=reward)
        reward_path.write_text(str(int(reward))+'\n')
        save(logs/'adapter_result.json',rec)
        print(json.dumps({'qid':cfg['qid'],'status':rec['status'],'returncode':rec['returncode'],'reward':rec.get('reward'),'logs':str(logs)},ensure_ascii=False))
        return 0
    except Exception as e:
        rec.update(status='infrastructure_error',error=str(e)); save(logs/'adapter_result.json',rec)
        print(json.dumps(rec,ensure_ascii=False),file=sys.stderr); return 2

if __name__=='__main__': raise SystemExit(main())
