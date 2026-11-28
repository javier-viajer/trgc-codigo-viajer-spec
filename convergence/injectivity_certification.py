import json, numpy as np
from pathlib import Path
from scipy.linalg import null_space
from injectivity_closure_audit import calc
import mpmath as mp
P=Path(__file__).parent

def reduced(r,g,k,mu):
 n=len(g); i,j=np.triu_indices(n,1); R=np.zeros((n,n)); R[i,j]=R[j,i]=r
 e,V=np.linalg.eigh(R); v=V[:,-1]; v*=np.sign(v.sum()); L=np.zeros((len(i),n)); L[np.arange(len(i)),i]=v[j]; L[np.arange(len(i)),j]=v[i]; L=L@V[:,:-1]; a=v[i]*v[j]; h=(g[i]*g[j]*a)**k; h/=h.sum(); D=k*h/a; K=L.T@(D[:,None]*L)-np.outer(L.T@h,D@L); return np.linalg.slogdet(np.eye(n-1)+mu/(1-mu)*K/(e[-1]-e[:-1])[:,None])

def check(r,g,k,mu):
 r=np.array(r);g=np.array(g); n=len(g);m=len(r); Q=null_space(np.ones((1,m))); T,sg,lg,J=calc(r,g,k,mu); J=Q.T@J@Q
 # independent finite differences along tangent, adaptive to positivity
 F=[]
 for q in Q.T:
  step=min(1e-6, .1*np.min(r[np.abs(q)>1e-12]/np.abs(q[np.abs(q)>1e-12])))
  F.append(Q.T@(calc(r+step*q,g,k,mu)[0]-calc(r-step*q,g,k,mu)[0])/(2*step))
 F=np.array(F).T
 # high precision independent bordered inverse, determinant lemma
 vals=[]
 for prec in [50,90]:
  with mp.workdps(prec):
   rr=list(map(lambda x:mp.mpf(str(x)),r)); rr=[x/sum(rr) for x in rr]; gg=list(map(lambda x:mp.mpf(str(x)),g)); kk=mp.mpf(str(k)); mm=mp.mpf(str(mu)); edges=[(int(i),int(j)) for i,j in zip(*np.triu_indices(n,1))]; R=mp.matrix(n); A=mp.matrix(m,n)
   for l,(i,j) in enumerate(edges):R[i,j]=R[j,i]=rr[l]
   e,V=mp.eigsy(R); v=V[:,n-1]; v=v*mp.sign(sum(v)); rho=e[n-1]; h=[]; a=[]
   for l,(i,j) in enumerate(edges):
    A[l,i]=v[j];A[l,j]=v[i];a.append(v[i]*v[j]);h.append((gg[i]*gg[j]*a[-1])**kk)
   h=mp.matrix([x/sum(h) for x in h]); D=mp.diag([kk*h[l]/a[l] for l in range(m)]); W=V[:,:n-1]; L=A*W; G=mp.diag([rho-e[l] for l in range(n-1)]); K=L.T*D*L-(L.T*h)*(mp.matrix([[1]*m])*D*L); det=mp.det(mp.eye(n-1)+mm/(1-mm)*G**-1*K); vals.append(mp.nstr(det,35))
 return dict(sign=sg,logabs=lg,reduced_high_precision=vals,fd_sign=int(np.linalg.slogdet(F)[0]),fd_error=float(np.max(abs(F-J))),min_singular=float(np.linalg.svd(J,compute_uv=False)[-1]))

def main():
 old=json.loads((P/'injectivity_closure_results.json').read_text()); w=old['worst']; rng=np.random.default_rng(52);rng.dirichlet(np.ones(6),size=100); cases=[]; counts=[]
 for eps in [.05,.15]:
  g=np.repeat((1-eps*np.arange(1,7))**(-.5),4)
  for k in [.5,1.5,2.5,5]:
   for mu in [.2,.9,.99]:
    count=0
    for q in range(100):
     r=rng.dirichlet(np.full(276,.2 if q%2 else 1.)); sign,log=reduced(r,g,k,mu)
     if sign<0:cases.append(dict(epsilon=eps,gamma=k,mu=mu,index=q,r=r.tolist(),g=g.tolist(),reduced_log=float(log)));count+=1
    counts.append(count)
 out=dict(counts=counts,canonical=cases,extreme=w)
 for c in [w,*cases]:
  r=c['r'];g=c['g'];k=c['gamma'];mu=c['mu'];c['negative_check']=check(r,g,k,mu);c['uniform_check']=check(np.ones(len(r))/len(r),g,k,mu)
 (P/'injectivity_certification_results.json').write_text(json.dumps(out,indent=2));print([(c.get('epsilon'),c.get('index'),c['negative_check'],c['uniform_check']) for c in [w,*cases]])
if __name__=='__main__':main()
