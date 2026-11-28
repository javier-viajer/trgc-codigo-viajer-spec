import numpy as np,json,itertools,scipy
from pathlib import Path
from scipy.optimize import root
from heterogeneous_simplex_basins_audit import I,J,G

def step(r,gamma,g):
 a=np.zeros((len(r),3,3)); a[:,I,J]=r;a[:,J,I]=r
 e,v=np.linalg.eigh(a);v=abs(v[:,:,-1]);w=g[I]*g[J];h=(w*v[:,I]*v[:,J])**gamma;h/=h.sum(1)[:,None];return .8*r+.2*h

def run(r,gamma,g=G):
 r=r.copy();end=r.copy();ids=np.arange(len(r));lab=np.full(len(r),4)
 for t in range(1,20001):
  s=step(r,gamma,g);done=abs(s-r).max(1)<1e-12;end[ids[done]]=s[done];lab[ids[done]]=3;ids=ids[~done];r=s[~done]
  if not len(ids):break
 end[ids]=r;m=(lab==3)&(end.max(1)>1-1e-7);lab[m]=end[m].argmax(1)
 return lab,end,dict(counts=np.bincount(lab,minlength=5).tolist(),iterations=t)

def main():
 o=dict(labels=['E12','E13','E23','nonvertex_stationary','unresolved'],numpy=np.__version__,scipy=scipy.__version__,campaign=[],spectra=[],homogeneous=[],permutations=[],boundaries=[])
 for seed,n,gs in [(50,256,[1.56,1.57]),(51,512,[1.56,1.57]),(49,32,[1.565,1.5655,1.5656,1.566])]:
  r=np.random.default_rng(seed).dirichlet(np.ones(3),n);old=None
  for gamma in gs:
   l,e,d=run(r,gamma);d.update(seed=seed,n=n,gamma=gamma)
   if old is not None:
    m=np.zeros((5,5),int);np.add.at(m,(old,l),1);d['transition']=m.tolist()
   old=l;o['campaign'].append(d);print(d,flush=True)
   if np.any(l==3):
    x=e[l==3].mean(0);f=lambda u:step(np.array([[*u,1-u.sum()]]),gamma,G)[0,:2];h=1e-6;j=np.column_stack([(f(x[:2]+h*v)-f(x[:2]-h*v))/(2*h) for v in np.eye(2)]);o['spectra'].append(dict(gamma=gamma,seed=seed,point=x.tolist(),spread=float(np.ptp(e[l==3],axis=0).max()),residual=float(abs(step(x[None],gamma,G)[0]-x).max()),eigenvalues=np.linalg.eigvals(j).tolist()))
 r=np.random.default_rng(52).dirichlet(np.ones(3),128)
 for gamma in [.8,1.,1.5,2.5,3.5]:
  l,e,d=run(r,gamma,np.ones(3));d.update(gamma=gamma,wrong_vertex=int(np.sum((l<3)&(l!=r.argmax(1)))),nonuniform_interior=int(np.sum((l==3)&(abs(e-1/3).max(1)>1e-6))));o['homogeneous'].append(d)
 for p in itertools.permutations(range(3)):
  k=[list(zip(I,J)).index(tuple(sorted((p[i],p[j])))) for i,j in zip(I,J)];o['permutations'].append(dict(p=p,error=float(abs(step(r[:,k],1.5,G[list(p)])-step(r,1.5,G)[:,k]).max())))
 for gamma in [1.5,1.57,2.5]:
  a=np.eye(3)*.97+.01;l,_,_=run(a,gamma);pairs=list(itertools.combinations(range(3),2));lo=np.array([a[i] for i,j in pairs]);hi=np.array([a[j] for i,j in pairs]);ll=np.array([l[i] for i,j in pairs]);hh=np.array([l[j] for i,j in pairs]);steps=0
  for _ in range(20):
   mid=(lo+hi)/2;m,_,_=run(mid,gamma)
   if np.any(m==4):break
   same=m==ll;lo[same]=mid[same];hi[~same]=mid[~same];hh[~same]=m[~same];steps+=1
  o['boundaries'].append(dict(gamma=gamma,steps=steps,lo=lo.tolist(),hi=hi.tolist(),labels_lo=ll.tolist(),labels_hi=hh.tolist(),widths=np.linalg.norm(hi-lo,axis=1).tolist()))
 Path(__file__).with_name('heterogeneous_simplex_controls_results.json').write_text(json.dumps(o,indent=2)+'\n')
if __name__=='__main__':main()
