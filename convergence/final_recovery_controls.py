import json, hashlib
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from injectivity_interval_certificate import certify
from injectivity_regimes_audit import calc, sign
P=Path(__file__).parent
src=json.loads((P/'injectivity_certification_results.json').read_text())
c=dict(src['extreme'],mu=.2)
out={'moderate_update':certify(c,False),'quotient':[],'canonical_scan':[]}
for c in json.loads((P/'collision_interval_results.json').read_text())['cases']:
 a=sorted(map(Q,c['a_rational'])); b=[tuple(map(Q,s.strip('[]').split(', '))) for s in c['b_intervals']]; lo=sorted(x[0] for x in b); hi=sorted(x[1] for x in b)
 gaps=[max(l-x,x-h,Q(0)) for x,l,h in zip(a,lo,hi)]; k=max(range(len(a)),key=lambda i:gaps[i]);out['quotient'].append(dict(n=c['n'],epsilon=c['epsilon'],sorted_index=k,gap_lower=str(gaps[k]),inequivalent=gaps[k]>0))
rng=np.random.default_rng(53)
for eps in [.05,.15]:
 g=np.repeat((1-eps*np.arange(1,7))**(-.5),4);m=276
 for gamma in [1.01,1.5,2.5,5.]:
  best=0.; witness=None; neg=0
  for q in range(500):
   r=rng.dirichlet(np.full(m,[.03,.1,.3,1.][q%4]));r=.9999*r+.0001/m
   G=calc(r,g,gamma,.2)[1]; ev=np.linalg.eigvals(G); v=min([0.]+[z.real for z in ev if abs(z.imag)<1e-8]);
   if v<best:best=float(v);witness=r.tolist()
   neg+=sign(G,.2)<0
  row=dict(epsilon=eps,gamma=gamma,mu=.2,samples=500,negative=neg,min_real_eigenvalue=best,witness=witness);out['canonical_scan'].append(row);print(eps,gamma,neg,best,flush=True)
  if neg and witness is not None:
   try:row['certificate']=certify(dict(g=g.tolist(),r=witness,epsilon=eps,gamma=gamma,mu=.2),False)
   except Exception as e:row['certificate_error']=repr(e)
(P/'final_recovery_controls.json').write_text(json.dumps(out,indent=2));print(out['moderate_update']['det_interval'],out['quotient'])
