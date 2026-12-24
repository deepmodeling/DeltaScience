"""Run two Adam updates from a verifier-provided state and Brownian batches."""
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import numpy as np
import torch
from deep_bsde_reference import StackedSubnets, bs_default_risk,allen_cahn,reaction_diffusion,hjb

def perform(config_path,output_path):
    torch.set_num_threads(1)
    cp=Path(config_path);c=json.loads(cp.read_text());N=c['N'];T=c['T'];dt=T/N
    with np.load(cp.parent/c['initial'],allow_pickle=False) as f:
        arrays={k:f[k] for k in f.files}
    y0=torch.nn.Parameter(torch.from_numpy(arrays.pop('y0')).clone())
    z0=torch.nn.Parameter(torch.from_numpy(arrays.pop('z0')).clone())
    net=StackedSubnets(N-1,torch.Generator().manual_seed(0),c['hidden'],c['residual'])
    net=net.to(dtype=y0.dtype)
    net.load_state_dict({k:torch.from_numpy(v) for k,v in arrays.items()})
    pde={'bs':bs_default_risk,'ac':allen_cahn,'rd':reaction_diffusion}.get(c['pde'])
    pde=pde() if pde else hjb(c['lam'])
    opt=torch.optim.Adam([y0,z0]+list(net.parameters()),lr=c['learning_rate'],eps=1e-8)
    with np.load(cp.parent/c['batches'],allow_pickle=False) as f:
        xs=torch.from_numpy(f['x']);dws=torch.from_numpy(f['dw'])
    for x,dw in zip(xs,dws):
        B=x.shape[0];zall=net(x[:,:,1:N].permute(2,0,1))/100
        y=y0.expand(B)
        for n in range(N):
            z=z0.expand(B,100) if n==0 else zall[n-1]
            y=y-dt*pde['f'](n*dt,x[:,:,n],y,z)+(z*dw[:,:,n]).sum(1)
        loss=((y-pde['g'](T,x[:,:,N]))**2).mean()
        opt.zero_grad();loss.backward();opt.step()
    result={'y0':y0.detach().numpy(),'z0':z0.detach().numpy()}
    result.update({k:v.detach().numpy() for k,v in net.state_dict().items()})
    np.savez_compressed(output_path,**result)

if __name__=='__main__':perform(sys.argv[1],sys.argv[2])
