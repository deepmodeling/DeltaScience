"""Independent NumPy BSDE replay. Finite rollouts are required; MSE is diagnostic.
Loads data-only arrays, never executes submitted Python or unpickles objects.
"""
import argparse
import json
import math
from pathlib import Path
import numpy as np

def evaluate(path, config, seed, batches=16, audit=None):
    kind=config['pde']; hidden=config['hidden']; residual=config['residual']
    N=40 if kind=='bs' else 30 if kind=='rd' else 20
    T=.3 if kind=='ac' else 1.; dt=T/N; d=100; B=64
    widths=[d]+list(hidden)+[d]
    expected={'y0':(1,), 'z0':(1,d)}
    for k,w in enumerate(widths):
        expected[f'gammas.{k}']=(N-1,1,w); expected[f'betas.{k}']=(N-1,1,w)
        if k: expected[f'weights.{k-1}']=(N-1,widths[k-1],w)
    with np.load(path,allow_pickle=False) as data:
        if set(data.files)!=set(expected): raise ValueError('checkpoint key mismatch')
        a={k:data[k] for k in data.files}
    for k,shape in expected.items():
        if a[k].shape!=shape or a[k].dtype.kind!='f' or not np.isfinite(a[k]).all():
            raise ValueError('invalid array '+k)
    def bn(h,k):
        return (h-h.mean(axis=1,keepdims=True))/np.sqrt(h.var(axis=1,keepdims=True)+1e-6)*a[f'gammas.{k}']+a[f'betas.{k}']
    def network(x):
        h=bn(x,0)
        for k in range(len(widths)-2):
            u=np.maximum(bn(h@a[f'weights.{k}'],k+1),0)
            h=h+u if residual else u
        return bn(h@a[f'weights.{len(widths)-2}'],len(widths)-1)/d
    def exact(t,x): return 1.6+np.sin(.1*x.sum(axis=1))*math.exp((t-1)*.5)
    def terminal(x):
        if kind=='bs': return x.min(axis=1)
        if kind=='ac': return 1/(2+.4*(x*x).sum(axis=1))
        if kind=='rd': return exact(1,x)
        return np.log(.5*(1+(x*x).sum(axis=1)))
    def driver(t,x,y,z):
        if kind=='bs':
            q=np.where(y<50,.2,np.where(y>=70,.02,-.009*(y-50)+.2))
            return -(1/3)*q*y-.02*y
        if kind=='ac': return y-y**3
        if kind=='rd': return np.minimum(1,(y-exact(t,x))**2)
        return -.5*config['lam']*(z*z).sum(axis=1)
    rng=np.random.default_rng(seed); residuals=[]; baselines=[]
    for batch in range(batches):
        dw=(rng.standard_normal((B,d,N))*math.sqrt(dt)).astype(np.float32)
        x=np.empty((B,d,N+1),dtype=np.float32);x[:,:,0]=100 if kind=='bs' else 0
        for n in range(N):
            if kind=='bs': x[:,:,n+1]=(1+.02*dt)*x[:,:,n]+.2*x[:,:,n]*dw[:,:,n]
            else:x[:,:,n+1]=x[:,:,n]+(1 if kind=='rd' else math.sqrt(2))*dw[:,:,n]
        inputs=x[:,:,1:N].transpose(2,0,1)
        zall=network(inputs)
        if audit is not None: audit(inputs,zall)
        y=np.full(B,a['y0'][0]); base=y.copy(); zero=np.zeros((B,d),dtype=np.float32)
        for n in range(N):
            z=np.broadcast_to(a['z0'],(B,d)) if n==0 else zall[n-1]
            y=y-dt*driver(n*dt,x[:,:,n],y,z)+(z*dw[:,:,n]).sum(axis=1)
            base=base-dt*driver(n*dt,x[:,:,n],base,zero)
        g=terminal(x[:,:,N]); residuals.extend(((y-g)**2).tolist());baselines.extend(((base-g)**2).tolist())
    result=dict(y0=float(a['y0'][0]),terminal_mse=float(np.mean(residuals)),
                zero_gradient_mse=float(np.mean(baselines)),paths=B*batches,
                mse_standard_error=float(np.std(residuals,ddof=1)/math.sqrt(len(residuals))))
    if not all(math.isfinite(v) for v in result.values()):raise ValueError('nonfinite BSDE rollout')
    return result

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('checkpoint');p.add_argument('--seed',type=int,default=20261102);p.add_argument('--batches',type=int,default=16)
    args=p.parse_args();path=Path(args.checkpoint)
    config=json.loads(path.with_suffix('.json').read_text())['config']
    print(json.dumps(evaluate(path,config,args.seed,args.batches),indent=2))
