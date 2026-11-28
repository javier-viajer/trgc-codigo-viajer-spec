import json
from pathlib import Path
import numpy as np
from scipy.optimize import brentq, root
P=Path(__file__).parent

def calc(r,g,k,mu):
 n=len(g);i,j=np.triu_indices(n,1);m=len(i);R=np.zeros((n,n));R[i,j]=R[j,i]=r
 e,V=np.linalg.eigh(R);v=abs(V[:,-1]);a=v[i]*v[j];A=np.zeros((m,n));A[np.arange(m),i]=v[j];A[np.arange(m),j]=v[i];L=A@V[:,:-1];h=(g[i]*g[j]*a)**k;h/=h.sum();D=k*h/a;F=D[:,None]*L-h[:,None]*(D@L);G=L.T@F/(e[-1]-e[:-1])[:,None];return (1-mu)*r+mu*h,G,F,L,e[-1]-e[:-1]
def sign(G,mu):return int(np.linalg.slogdet(np.eye(len(G))+mu/(1-mu)*G)[0])
def main():
 src=json.loads((P/'injectivity_certification_results.json').read_text());out=[]
 for c in [src['extreme'],*src['canonical']]:
  g=np.array(c['g']);r=np.array(c['r']);r/=r.sum();u=np.ones_like(r)/len(r);r=.999*r+.001*u;k=c['gamma'];mu=c['mu'];G=calc(r,g,k,mu)[1];ev=np.linalg.eigvals(G);thresholds=sorted(float(1/(1-z.real)) for z in ev if abs(z.imag)<1e-9 and z.real<0);d={'n':len(g),'epsilon':c.get('epsilon'),'gamma':k,'thresholds':thresholds,'signs':{str(a):sign(G,a) for a in [.2,.5,.8,.9,.95,.99]},'collision':None}
  t=brentq(lambda t:np.linalg.det(np.eye(len(G))+mu/(1-mu)*calc(u+t*(r-u),g,k,mu)[1]),0,1,xtol=1e-13);d['path_singularity']=t
  x=u+t*(r-u);_,G,F,L,gap=calc(x,g,k,mu);_,_,vh=np.linalg.svd(np.eye(len(G))+mu/(1-mu)*G);direction=F@vh[-1];direction/=np.linalg.norm(direction);step=min(.001,.1*min(x[abs(direction)>1e-14]/abs(direction[abs(direction)>1e-14])))
  for fac in [1,3,.3,10]:
   a=x+fac*step*direction;b=x-fac*step*direction
   if min(a)<=0 or min(b)<=0:continue
   T=calc(a,g,k,mu)[0]
   # solve using nodal log ratios, reconstruct residual from target
   n=len(g);i,j=np.triu_indices(n,1)
   def reconstruct(y):
    v=np.exp(np.r_[y,0]-max(0,max(y)));v/=np.linalg.norm(v);h=(g[i]*g[j]*v[i]*v[j])**k;h/=h.sum();return v,(T-mu*h)/(1-mu)
   def f(y):
    v,s=reconstruct(y);R=np.zeros((n,n));R[i,j]=R[j,i]=s;w=R@v;return (w-(v@w)*v)[:-1]
   B=np.zeros((n,n));B[i,j]=B[j,i]=b;v=abs(np.linalg.eigh(B)[1][:,-1]);sol=root(f,np.log(v[:-1]/v[-1]),tol=1e-11);_,s=reconstruct(sol.x)
   if min(s)>0:
    err=max(abs(calc(s,g,k,mu)[0]-T));dist=np.linalg.norm(s-a)
    if err<1e-10 and dist>1e-7:d['collision']={'a':a.tolist(),'b':s.tolist(),'max_error':float(err),'distance':float(dist),'min_edge':float(min(min(a),min(s)))};break
  out.append(d);print({**d,'collision':None if d['collision'] is None else {k:v for k,v in d['collision'].items() if k not in ['a','b']}},flush=True)
 (P/'injectivity_regimes_results.json').write_text(json.dumps(out,indent=2))
if __name__=='__main__':main()
