import numpy as np, json
from scipy.optimize import root
from pathlib import Path
G=np.array([1.,1.1,1.2]); W=G[[0,0,1]]*G[[1,2,2]]; MU=.2
I,J=np.triu_indices(3,1)
def step(r,gamma):
 a=np.zeros((len(r),3,3)); a[:,I,J]=r; a[:,J,I]=r
 e,v=np.linalg.eigh(a); v=np.abs(v[:,:,-1]); h=(W*v[:,I]*v[:,J])**gamma; h/=h.sum(axis=1)[:,None]
 q=1+1/gamma; L=e[:,-1]/np.sum(r**q/W,axis=1)**(1/q)
 return (1-MU)*r+MU*h,L

def run():
 rng=np.random.default_rng(49); initial=rng.dirichlet(np.ones(3),4096); ordered=np.sort(initial,axis=1); out=[]; previous=None; transitions=None
 for gamma in [1.4,1.5,1.56,1.57,1.7,2.5]:
  r=initial.copy(); active=np.arange(len(r)); end=r.copy(); mininc=0.; maxmass=0.; it=0
  for it in range(1,20001):
   if not len(active): break
   s,L=step(r,gamma); _,L2=step(s,gamma); mininc=min(mininc,float(np.min(L2-L))); maxmass=max(maxmass,float(np.max(abs(s.sum(axis=1)-1))))
   done=np.max(abs(s-r),axis=1)<1e-12; end[active[done]]=s[done]; active=active[~done]; r=s[~done]
  end[active]=r; labels=np.full(len(end),3); labels[np.max(end,axis=1)>1-1e-7]=np.argmax(end[np.max(end,axis=1)>1-1e-7],axis=1); labels[active]=4
  if gamma==1.57:
   transitions=np.zeros((5,5),dtype=int); np.add.at(transitions,(previous,labels),1); transitions=transitions.tolist()
  previous=labels.copy()
  interior=end[labels==3]; counts=np.bincount(labels,minlength=5); s,_=step(ordered,gamma); violation=int(np.sum(np.any(np.diff(s,axis=1)<-1e-12,axis=1)))
  mask=np.all(np.diff(initial,axis=1)>=0,axis=1); excluded=int(np.sum(labels[mask]<2)); assert violation==excluded==0 and mininc>=-1e-12 and maxmass<1e-12
  out.append(dict(gamma=gamma,counts=counts.tolist(),interior_mean=interior.mean(axis=0).tolist() if len(interior) else None,interior_spread=float(np.max(np.ptp(interior,axis=0))) if len(interior) else None,ordered_initial_count=int(mask.sum()),ordered_excluded=excluded,ordered_step_violations=violation,min_lyapunov_increment=mininc,max_mass_error=maxmass,iterations=it)); print(out[-1],flush=True)
 r=np.array([[1/3+1e-4,1/3-1e-4,1/3]]); s,_=step(r,1.5); assert s[0,0]<s[0,1]
 result=dict(order_reversal_control=dict(initial=r[0].tolist(),updated=s[0].tolist()),paired_transition_1_56_to_1_57=transitions,seed=49,n=4096,weights=G.tolist(),mu=MU,labels=['E12','E13','E23','nonvertex_stationary','unresolved'],step_tolerance=1e-12,vertex_tolerance=1e-7,max_iterations=20000,numpy=np.__version__,results=out)
 Path(__file__).with_name('heterogeneous_simplex_basins_results.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__': run()
