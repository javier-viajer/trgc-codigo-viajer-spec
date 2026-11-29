import numpy as np,json
from pathlib import Path
P=Path(__file__).parent
I,J=np.triu_indices(24,1); A=np.arange(24)%6==5; K=A[I].astype(int)+A[J]; rng=np.random.default_rng(20261129)
X=np.concatenate([rng.dirichlet(np.full(276,c),300) for c in [.1,1,10]])
labels=np.array([rng.choice(24,4,replace=False) for _ in X]); mask=np.zeros((900,24),int); np.put_along_axis(mask,labels,1,axis=1); L=mask[:,I]+mask[:,J]
rows=[]; records=[]
def stats(x):
 m=x.mean(); q=1.96*x.std(ddof=1)/np.sqrt(len(x));return [float(m),float(m-q),float(m+q)]
for gamma in [.5,1,1.5,2.5,5,10]:
 for eps in [0,.05,.15,.165]:
  g=(1-eps*(np.arange(24)%6+1))**(-.5); r=X.copy(); active=np.arange(900); steps=np.zeros(900,int)
  for it in range(1,1001):
   if not len(active):break
   z=r[active]; M=np.zeros((len(z),24,24)); M[:,I,J]=M[:,J,I]=z
   _,v=np.linalg.eigh(M); u=(np.abs(v[:,:,-1])*g)**gamma; h=u[:,I]*u[:,J]; h/=h.sum(1)[:,None]; d=np.abs(h-z).sum(1); steps[active]=it
   done=d<1e-9; r[active]=np.where(done[:,None],z,.8*z+.2*h); active=active[~done]
  M=np.zeros((900,24,24)); M[:,I,J]=M[:,J,I]=r; _,v=np.linalg.eigh(M); u=(np.abs(v[:,:,-1])*g)**gamma; h=u[:,I]*u[:,J]; h/=h.sum(1)[:,None]; res=np.abs(h-r).sum(1)
  a=r@K/2; b=(r*L).sum(1)/2; mx=r.max(1); edge=r.argmax(1); ok=res<1e-9; e=ok&(mx>1-1e-7)
  row=dict(epsilon=eps,gamma=gamma,mu=.2,n=900,mean_ci=stats(a),random_label_ci=stats(b),paired_difference_ci=stats(a-b),converged=int(sum(ok)),max_residual=float(max(res)),edge_like=int(sum(e)),edge_categories=[int(sum(e&(K[edge]==k))) for k in range(3)],strata=[stats(a[i:i+300]) for i in [0,300,600]])
  rows.append(row); records.extend(dict(epsilon=eps,gamma=gamma,id=i,alpha=[.1,1,10][i//300],apical=float(a[i]),random_label=float(b[i]),residual=float(res[i]),steps=int(steps[i]),max_edge=float(mx[i]),edge_category=int(K[edge[i]])) for i in range(900)); print(row,flush=True)
  (P/'apical_results.json').write_text(json.dumps(dict(seed=20261129,rows=rows),indent=2)); (P/'apical_trajectories.jsonl').write_text('\n'.join(map(json.dumps,records))+'\n')
