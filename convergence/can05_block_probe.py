import numpy as np,json
from pathlib import Path
from injectivity_regimes_audit import calc
rng=np.random.default_rng(56); N=24;i,j=np.triu_indices(N,1)
results=[]
for eps in [.05,.15,.165]:
 g=np.repeat((1-eps*np.arange(1,7))**(-.5),4)
 for gamma in [1.5,2.5,5,10,20]:
  best=0.; witness=None
  for t in range(2500):
   perm=rng.permutation(N); m=int(rng.integers(2,13)); A=perm[:m]; B=perm[m:];u=np.zeros(N);w=u.copy();u[A]=1/np.sqrt(m);w[B]=1/np.sqrt(N-m)
   theta=rng.uniform(.001,np.pi/2-.001);a=np.cos(theta);b=np.sin(theta);v=a*u+b*w;z=b*u-a*w
   p=v[i]*v[j];x=z[i]*v[j]+v[i]*z[j];h=(g[i]*g[j]*p)**gamma;h/=h.sum();c=gamma*(np.dot(h,x*x/p)-np.dot(h,x)*np.dot(h,x/p))
   if c<best:best=float(c);witness=dict(A=A.tolist(),theta=theta)
  row=dict(epsilon=eps,gamma=gamma,samples=2500,minimum=best,witness=witness)
  if witness:
   A=np.array(witness['A']); B=np.setdiff1d(np.arange(N),A);m=len(A);n=len(B);a=np.cos(witness['theta']);b=np.sin(witness['theta']);R=np.zeros((N,N));rho=1/(N/2);R[np.ix_(A,A)]=rho/(m-1);R[np.ix_(B,B)]=rho/(n-1);np.fill_diagonal(R,0)
   row['tests']=[]
   for d in [1e-4,1e-6,1e-8]:
    Q=R.copy();Q[np.ix_(A,B)]=Q[np.ix_(B,A)].T if False else d/np.sqrt(m*n);Q[np.ix_(B,A)]=d/np.sqrt(m*n);Q[np.ix_(A,A)]+=d*(a/b-b/a)/(m-1);np.fill_diagonal(Q,0);r=Q[i,j];r/=r.sum();G=calc(r,g,gamma,.2)[1];ev=np.linalg.eigvals(G);row['tests'].append(dict(d=d,min_real=float(min([e.real for e in ev if abs(e.imag)<1e-6])),sign=int(np.linalg.slogdet(np.eye(23)+.25*G)[0]),r=r.tolist()))
  results.append(row); print(eps,gamma,best,[(x['d'],x['min_real'],x['sign']) for x in row.get('tests',[])],flush=True)
Path(__file__).with_name('can05_block_results.json').write_text(json.dumps(results,indent=2))
