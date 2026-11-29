import json, hashlib
from pathlib import Path
import numpy as np
from scipy.stats import norm
P=Path(__file__).parent
rows=json.loads((P/'apical_results.json').read_text())['rows']
records=[json.loads(s) for s in (P/'apical_trajectories.jsonl').read_text().splitlines()]
assert len(records)==21600 and len(rows)==24
z=norm.ppf(1-.05/(2*24)); out=[]
for row in rows:
 e,g=row['epsilon'],row['gamma']; rr=sorted([r for r in records if (r['epsilon'],r['gamma'])==(e,g)],key=lambda r:r['id']);assert [r['id'] for r in rr]==list(range(900));assert all(r['alpha']==[.1,1,10][i//300] for i,r in enumerate(rr))
 a=np.array([r['apical'] for r in rr]);b=np.array([r['random_label'] for r in rr]);res=np.array([r['residual'] for r in rr]);ok=res<1e-9;edge=ok & (np.array([r['max_edge'] for r in rr])>1-1e-7); cats=[int(sum(edge & (np.array([r['edge_category'] for r in rr])==k))) for k in range(3)]
 assert np.isfinite(a).all() and np.all((a>=0)&(a<=1+1e-12));assert sum(ok)==row['converged'] and cats==row['edge_categories'];assert abs(a.mean()-row['mean_ci'][0])<1e-12
 def ci(x):
  s=x.reshape(3,300);se=np.sqrt(np.sum(s.var(axis=1,ddof=1)/300)/9);return [float(x.mean()),float(x.mean()-z*se),float(x.mean()+z*se)]
 out.append(dict(epsilon=e,gamma=g,converged=int(sum(ok)),mass=ci(a),paired_random_label=ci(a-b),converged_mean=float(a[ok].mean()) if ok.any() else None,edge_categories=cats,unresolved_limit_mean_bounds=[float(a[ok].sum()/900),float((a[ok].sum()+sum(~ok))/900)],strata=[float(x.mean()) for x in a.reshape(3,300)]))
result=dict(total=len(records),converged=sum(r['converged'] for r in out),interval_method='stratified normal approximation, Bonferroni 24 per contrast family; not rigorous confidence bounds',limit_bounds_note='sensitivity only: treats tolerance-satisfied endpoints as exact, unresolved endpoints arbitrary in [0,1]',rows=out)
(P/'apical_statistics_audit.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
print('Validated',len(records),'records;',result['converged'],'tolerance satisfied')
