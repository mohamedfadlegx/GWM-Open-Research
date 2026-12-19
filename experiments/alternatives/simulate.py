import numpy as np, csv,json
from scipy.stats import beta,t
from pathlib import Path
P=json.loads(Path('protocol.json').read_text()); n=P['n']; R=P['replications']; B=P['bootstrap_draws']; rng=np.random.default_rng(P['seed'])
def ci(k): return (0 if k==0 else beta.ppf(.025,k,R-k+1),1 if k==R else beta.ppf(.975,k+1,R-k))
def data(phi,h,e,reg):
 z=rng.normal(size=(R,n+h+200)); x=z.copy()
 for i in range(1,x.shape[1]): x[:,i]+=phi*x[:,i-1]
 x=np.lib.stride_tricks.sliding_window_view(x[:,200:],h,axis=1).sum(-1)[:,:n]/np.sqrt((h+2*sum((h-k)*phi**k for k in range(1,h)))/(1-phi**2))
 if reg: x[:,60:]*=3
 return x-e
sc=[(f'null_{p}_{h}',p,h,0,False) for p in P['null_phi'] for h in P['horizons']]+[('regime',.5,10,0,True)]+[(f'power_{e}',.5,10,e,False) for e in P['matched_effects']]
with open('results.csv','w') as f:
 w=csv.writer(f); w.writerow(['scenario','phi','h','effect','method','rejections','rate','ci_low','ci_high'])
 for name,p,h,e,reg in sc:
  x=data(p,h,e,reg); obs=x.mean(1); d=x-obs[:,None]; out={}
  for L in [10,20]:
   g=rng.normal(size=(B,n+L-1)); weights=np.lib.stride_tricks.sliding_window_view(g,L,axis=1).sum(-1)/np.sqrt(L)
   out[f'DWB{L}']=(1+(weights@d.T/n<=obs).sum(0))/(B+1)
   starts=rng.integers(0,n,size=(B,n//L)); idx=(starts[:,:,None]+np.arange(L))%n
   counts=np.array([np.bincount(a.ravel(),minlength=n) for a in idx]); out[f'MBB{L}']=(1+(counts@d.T/n<=obs).sum(0))/(B+1)
  v=(d*d).mean(1)
  for k in range(1,21): v+=2*(1-k/21)*(d[:,k:]*d[:,:-k]).sum(1)/n
  out['HAC20']=t.cdf(obs/np.sqrt(v/(n-1)),n-1)
  for m,pv in out.items():
   k=int((pv<=P['alpha']).sum()); w.writerow([name,p,h,e,m,k,k/R,*ci(k)])
