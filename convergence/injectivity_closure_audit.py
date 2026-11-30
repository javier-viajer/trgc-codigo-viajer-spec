import numpy as np,json
from scipy.linalg import null_space
from scipy.optimize import root
from pathlib import Path

def calc(r,g,k,mu):
 n=len(g); i,j=np.triu_indices(n,1); m=len(i); R=np.zeros((n,n)); R[i,j]=R[j,i]=r
 e,V=np.linalg.eigh(R); v=V[:,-1]; v*=np.sign(v.sum()); a=v[i]*v[j]; A=np.zeros((m,n)); A[np.arange(m),i]=v[j]; A[np.arange(m),j]=v[i]; W=V[:,:-1]; L=A@W; h=(g[i]*g[j]*a)**k; h/=h.sum(); D=k*h/a; J=(1-mu)*np.eye(m)+mu*(np.eye(m)-h[:,None])*0 if False else (1-mu)*np.eye(m)+mu*(np.diag(D)-np.outer(h,D))@((L/(e[-1]-e[:-1]))@L.T)
 Q=null_space(np.ones((1,m))); sign,log=np.linalg.slogdet(Q.T@J@Q); return (1-mu)*r+mu*h,int(sign),float(log),J

def main():
 p=Path(__file__).parent; old=json.loads((p/'kkt_injectivity_results.json').read_text()); w=old['worst']; r=np.array(w['r']);g=np.array(w['g']);k=w['gamma'];mu=w['mu']; T,sg,lg,_=calc(r,g,k,mu); uniform=np.ones_like(r)/len(r); out={'worst':w,'orientation':[calc(uniform,g,k,mu)[1:3],(sg,lg)],'preimages':[]}; rng=np.random.default_rng(52)
 def fun(y):
  x=np.r_[y,1-y.sum()]; return (calc(x,g,k,mu)[0]-T)[:-1]
 # constrain iterates via softmax
 def soft(y):
  z=np.r_[y,0.]; z=np.exp(z-z.max());return z/z.sum()
 def f(y):return (calc(soft(y),g,k,mu)[0]-T)[:-1]
 for x in [r,uniform,*rng.dirichlet(np.ones(len(r)),size=100)]:
  with np.errstate(all='ignore'):
   try:
    sol=root(f,np.log(x[:-1]/x[-1])); a=soft(sol.x); err=np.max(abs(calc(a,g,k,mu)[0]-T))
    if err<1e-10 and min(a)>0 and all(np.linalg.norm(a-np.array(b['r']))>1e-5 for b in out['preimages']):out['preimages'].append({'r':a.tolist(),'residual':float(err),'orientation':calc(a,g,k,mu)[1:3]})
   except (ValueError,np.linalg.LinAlgError):pass
 out['canonical']=[]
 # low-rank determinant lemma, avoid full tangent matrices
 for eps in [.05,.15]:
  g=np.repeat((1-eps*np.arange(1,7))**(-.5),4); n=24;i,j=np.triu_indices(n,1);m=len(i)
  for k in [.5,1.5,2.5,5]:
   for mu in [.2,.9,.99]:
    signs=[]
    for q in range(100):
     r=rng.dirichlet(np.full(m,.2 if q%2 else 1.)); R=np.zeros((n,n));R[i,j]=R[j,i]=r;e,V=np.linalg.eigh(R);v=abs(V[:,-1]);a=v[i]*v[j];A=np.zeros((m,n));A[np.arange(m),i]=v[j];A[np.arange(m),j]=v[i];L=A@V[:,:-1];h=(g[i]*g[j]*a)**k;h/=h.sum();D=k*h/a; K=L.T@(D[:,None]*L)-np.outer(L.T@h,D@L);sign,log=np.linalg.slogdet(np.eye(n-1)+mu/(1-mu)*K/(e[-1]-e[:-1])[:,None]);signs.append(int(sign))
    out['canonical'].append(dict(epsilon=eps,gamma=k,mu=mu,negative=signs.count(-1),zero=signs.count(0),samples=len(signs)))
 (p/'injectivity_closure_results.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
if __name__=='__main__':main()
