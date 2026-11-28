import json
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.optimize import brentq,root
from injectivity_regimes_audit import calc,sign
from col04_certificate import certify
P=Path(__file__).parent
c=json.loads((P/'can05_interval_results.json').read_text())[1]; r=np.array([float(Fraction(x)) for x in c['rational_edges']]); u=np.ones_like(r)/len(r); n=24;i,j=np.triu_indices(n,1);mu=.2
G=lambda e:np.repeat((1-e*np.arange(1,7))**(-.5),4)
def d(e,k,m):return np.linalg.det(np.eye(23)+m/(1-m)*calc(r,G(e),k,m)[1])
out={'scan':[]}
for k in [1.5,2.5,5,10,20]:
 for m in [.05,.1,.2,.5,.9]:
  es=np.linspace(.001,.1666,501); ds=[d(e,k,m) for e in es]; roots=[brentq(lambda e:d(e,k,m),a,b) for a,b,x,y in zip(es[:-1],es[1:],ds[:-1],ds[1:]) if x*y<0];out['scan'].append(dict(gamma=k,mu=m,roots=roots,negative_samples=int(sum(x<0 for x in ds))))
print(out,flush=True)
g=G(.165);k=10; t=brentq(lambda t:np.linalg.det(np.eye(23)+.25*calc(u+t*(r-u),g,k,mu)[1]),0,1);x=u+t*(r-u);_,J,F,L,gap=calc(x,g,k,mu);_,_,vh=np.linalg.svd(np.eye(23)+.25*J);direction=F@vh[-1];direction/=np.linalg.norm(direction);step=min(.001,.1*min(x[abs(direction)>1e-14]/abs(direction[abs(direction)>1e-14])))
for fac in [1,3,.3, .1,5]:
 a=x+fac*step*direction;b=x-fac*step*direction
 if min(a)<=0 or min(b)<=0:continue
 T=calc(a,g,k,mu)[0]
 def rec(y):
  v=np.exp(np.r_[y,0]-max(0,max(y)));v/=np.linalg.norm(v);h=(g[i]*g[j]*v[i]*v[j])**k;h/=h.sum();return v,(T-mu*h)/(1-mu)
 def f(y):
  v,s=rec(y);R=np.zeros((n,n));R[i,j]=R[j,i]=s;w=R@v;return (w-(v@w)*v)[:-1]
 B=np.zeros((n,n));B[i,j]=B[j,i]=b;v=abs(np.linalg.eigh(B)[1][:,-1]);sol=root(f,np.log(v[:-1]/v[-1]),tol=1e-11);_,s=rec(sol.x)
 if min(s)>0 and max(abs(calc(s,g,k,mu)[0]-T))<1e-10 and np.linalg.norm(s-a)>1e-7:
  out['collision']=dict(a=a.tolist(),b=s.tolist(),error=float(max(abs(calc(s,g,k,mu)[0]-T))),distance=float(np.linalg.norm(s-a)));print('collision',out['collision']['error'],out['collision']['distance'],flush=True)
  try:out['certificate']=certify(dict(g=g.tolist(),gamma=k,mu=mu),dict(epsilon=.165,collision=out['collision']))
  except Exception as e:out['certificate_error']=repr(e)
  break
(P/'can06_07_col04.json').write_text(json.dumps(out,indent=2))
