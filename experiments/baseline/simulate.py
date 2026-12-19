import numpy as np, csv
from scipy.stats import t, beta
N=120; R=1000; B=999; seed=862026
rng=np.random.default_rng(seed)
sign=rng.choice([-1.,1.],(B,N)); block=rng.choice([-1.,1.],(B,12))
def interval(k): return (0 if k==0 else beta.ppf(.025,k,R-k+1),1 if k==R else beta.ppf(.975,k+1,R-k))
def simulate(phi,h,effect,regime=False):
 z=rng.normal(size=(R,N+h+200)); x=z.copy()
 for i in range(1,x.shape[1]): x[:,i]+=phi*x[:,i-1]
 x=x[:,200:]; x=np.lib.stride_tricks.sliding_window_view(x,h,axis=1).sum(-1)[:,:N]; x/=np.sqrt(h+2*sum((h-k)*phi**k for k in range(1,h)))/np.sqrt(1-phi**2)
 if regime: x[:,60:]*=3
 x-=effect
 obs=x.sum(1); p1=(1+(sign@x.T<=obs).sum(0))/(B+1); p2=(1+(block@x.reshape(R,12,10).sum(2).T<=obs).sum(0))/(B+1)
 d=x-x.mean(1,keepdims=True); lag=h; v=(d*d).mean(1)
 for k in range(1,lag+1): v+=2*(1-k/(lag+1))*(d[:,k:]*d[:,:-k]).sum(1)/N
 p3=t.cdf(x.mean(1)/np.sqrt(v/(N-1)),N-1)
 return [p1,p2,p3]
scenarios=[('iid',0,1,0,False),('ar_weak',.2,1,0,False),('ar_medium',.5,1,0,False),('ar_strong',.8,1,0,False),('overlap3',0,3,0,False),('overlap5',0,5,0,False),('overlap10',0,10,0,False),('weak_effect',.5,10,.2,False),('medium_effect',.5,10,.5,False),('strong_effect',.5,10,.8,False),('variance_regime',.5,10,0,True)]
with open('results.csv','w') as f:
 w=csv.writer(f); w.writerow(['scenario','phi','horizon','effect_sd','method','rejections','rate','ci_low','ci_high'])
 for name,phi,h,effect,regime in scenarios:
  for method,p in zip(['iid_sign','block10_sign','HAC_lag_h'],simulate(phi,h,effect,regime)):
   k=int((p<=.05).sum()); w.writerow([name,phi,h,effect,method,k,k/R,*interval(k)])
