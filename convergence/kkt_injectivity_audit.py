import numpy as np,json
from scipy.linalg import null_space
from scipy.optimize import root
from pathlib import Path
rng=np.random.default_rng(49)
def calc(r,g,gamma,mu):
 n=len(g); i,j=np.triu_indices(n,1); B=np.zeros((n,n)); B[i,j]=B[j,i]=(1-mu)*r
 e,V=np.linalg.eigh(B); v=abs(V[:,-1]); U=V[:,:-1]; a=v[i]*v[j]; h=(g[i]*g[j]*a)**gamma; h*=mu/h.sum(); A=np.zeros((len(i),n)); A[np.arange(len(i)),i]=v[j]; A[np.arange(len(i)),j]=v[i]; L=A@U; D=gamma*h/a
 M=np.diag(e[-1]-e[:-1])+L.T@(D[:,None]*L); z=np.linalg.solve(M,-gamma*L.T@h); deriv=gamma*h.sum()+D@(L@z)
 return deriv,v,h,e[-1]-e[-2]
results=[]; worst=None; negatives=[]
for n in [3,4,24]:
 for mode in ['homogeneous','moderate','extreme']:
  for gamma in [.5,1,1.5,2.5,5]:
   for mu in [.2,.5,.9,.99]:
    vals=[]
    for k in range(100):
     g=np.ones(n) if mode=='homogeneous' else (1-np.linspace(.01,.9,n))**(-.5) if mode=='moderate' else np.exp(rng.uniform(-5,5,n))
     r=rng.dirichlet(np.full(n*(n-1)//2,.2 if k%2 else 1.)); d,v,h,gap=calc(r,g,gamma,mu); vals.append(float(d))
     if d < -1e-10: negatives.append(dict(n=n,mode=mode,gamma=gamma,mu=mu,r=r.tolist(),g=g.tolist(),derivative=float(d)))
     if worst is None or d<worst['derivative']: worst=dict(n=n,mode=mode,gamma=gamma,mu=mu,r=r.tolist(),g=g.tolist(),derivative=float(d),gap=float(gap))
    results.append(dict(n=n,mode=mode,gamma=gamma,mu=mu,min=min(vals),negative=sum(x< -1e-10 for x in vals)))
print('negative',sum(x['negative'] for x in results),'worst',worst)
Path('/mnt/data/kkt_injectivity_results.json').write_text(json.dumps(dict(seed=49,groups=results,worst=worst,negative_examples=negatives),indent=2))
