import json, hashlib
from pathlib import Path
import numpy as np
import mpmath as mp
from fractions import Fraction
P=Path(__file__).parent; iv=mp.iv; iv.dps=60

def I(x):
 f=Fraction(str(x)); return iv.mpf(f.numerator)/f.denominator

def certify(c,p):
 n=len(c['g']); edges=[(i,j) for i in range(n) for j in range(i+1,n)]; mu=I(c['mu']); k=I(c['gamma']); g=[I(x) for x in c['g']] if p['epsilon'] is None else [1/iv.sqrt(1-I(p['epsilon'])*(i//4+1)) for i in range(n)]
 a=list(map(Fraction,map(str,p['collision']['a']))); a=[x/sum(a) for x in a]; ar=list(map(I,a))
 def center(r):
  M=np.zeros((n,n)); i,j=np.triu_indices(n,1); M[i,j]=M[j,i]=list(map(float,r)); e,V=np.linalg.eigh(M); v=V[:,-1]; return iv.matrix([I(x) for x in [*(v/v.sum()),e[-1]]])
 def gen(x):
  h=[(g[i]*g[j]*x[i]*x[j])**k for i,j in edges]; z=sum(h); h=[v/z for v in h]; return h
 def system(x,target=None):
  h=gen(x) if target is not None else None
  r=ar if target is None else [(t-mu*w)/(1-mu) for t,w in zip(target,h)]
  R=iv.matrix(n); J=iv.matrix(n+1); F=iv.matrix(n+1,1)
  for (i,j),w in zip(edges,r):R[i,j]=R[j,i]=w
  for i in range(n):
   F[i]=sum(R[i,j]*x[j] for j in range(n))-x[n]*x[i]
   for j in range(n):J[i,j]=R[i,j]-(x[n] if i==j else 0)
   J[i,n]=-x[i]; J[n,i]=1
  F[n]=sum(x[i] for i in range(n))-1
  if target is not None:
   d=[sum(h[l] for l,(i,j) in enumerate(edges) if t in (i,j))*k/x[t] for t in range(n)]
   for l,(i,j) in enumerate(edges):
    for t in range(n):
     dh=h[l]*((k/x[t] if t in (i,j) else 0)-d[t]); dr=-mu/(1-mu)*dh
     J[i,t]+=dr*x[j]; J[j,t]+=dr*x[i]
  return F,J,r
 def bound(x,target,radius):
  r=I(radius); box=iv.matrix([t+iv.mpf([-1,1])*r for t in x]); F,J,_=system(x,target); _,JB,rb=system(box,target)
  C=iv.matrix(np.linalg.inv(np.array([[float(J[i,j].mid) for j in range(n+1)] for i in range(n+1)])).tolist()); E=iv.eye(n+1)-C*JB
  q=max(sum(abs(E[i,j]).b for j in range(n+1)).b for i in range(n+1)); eta=max(abs(t).b for t in C*F); b=eta+q*r
  print('bounds',n,radius,float(q.b),float(b.b),flush=True); assert q<1 and b.b<r.a and all(t.a>0 for t in box[:n]); return box,rb,dict(radius=radius,q=str(q),eta=str(eta),inclusion=str(b))
 x,_,ca=bound(center(a),None,'5e-15'); T=[(1-mu)*w+mu*h for w,h in zip(ar,gen(x))]
 y,rb,cb=bound(center(p['collision']['b']),T,'2e-9'); assert all(w.a>0 for w in rb)
 sep=max(abs(w-z).a for w,z in zip(ar,rb)); assert sep>0
 return dict(n=n,epsilon=p['epsilon'],gamma=c['gamma'],mu=c['mu'],a_certificate=ca,b_certificate=cb,min_b_edge=str(min(w.a for w in rb)),separation_lower=str(sep),a_rational=[str(w) for w in a],b_intervals=[str(w) for w in rb],target_intervals=[str(w) for w in T])

if __name__=='__main__':
 s=P/'injectivity_regimes_results.json'; t=P/'injectivity_certification_results.json'; p=json.loads(s.read_text()); c=json.loads(t.read_text()); out=[]
 for a,b in zip([c['extreme'],*c['canonical']],p):
  try: z=certify(a,b);out.append(z);print({k:v for k,v in z.items() if k not in ['a_rational','b_intervals','target_intervals']},flush=True)
  except Exception as e: __import__("traceback").print_exc(); out.append(dict(n=b['n'],epsilon=b['epsilon'],error=repr(e)));print(repr(e),flush=True)
 (P/'collision_interval_results.json').write_text(json.dumps(dict(source_sha256=[hashlib.sha256(x.read_bytes()).hexdigest() for x in [s,t]],cases=out),indent=2))
