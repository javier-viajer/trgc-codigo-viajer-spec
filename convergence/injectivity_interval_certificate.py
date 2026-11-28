import json, hashlib
from pathlib import Path
import numpy as np
import mpmath as mp
from fractions import Fraction
P=Path(__file__).parent
mp.iv.dps=60
iv=mp.iv

def I(x):
 x=Fraction(str(x));return iv.mpf(x.numerator)/iv.mpf(x.denominator)
def mid(x):return float(x.mid)
def mag(x):return max(abs(x.a),abs(x.b))
def det(A):
 A=iv.matrix(A); d=iv.mpf(1)
 for k in range(A.rows):
  p=max(range(k,A.rows),key=lambda j:abs(mid(A[j,k])))
  if 0 in A[p,k]:raise ArithmeticError('pivot contains zero')
  if p!=k:
   for j in range(k,A.cols): A[k,j],A[p,j]=A[p,j],A[k,j]
   d=-d
  a=A[k,k];d*=a
  for i in range(k+1,A.rows):
   f=A[i,k]/a
   for j in range(k+1,A.cols):A[i,j]-=f*A[k,j]
 return d

def certify(c,uniform):
 n=len(c['g']); edges=[(i,j) for i in range(n) for j in range(i+1,n)];m=len(edges)
 r=[Fraction(str(x)) for x in c['r']]; total=sum(r);r=[Fraction(1,m) if uniform else Fraction(999,1000)*x/total+Fraction(1,1000*m) for x in r]
 R=iv.matrix(n); rn=np.zeros((n,n))
 for (i,j),x in zip(edges,r):R[i,j]=R[j,i]=I(x);rn[i,j]=rn[j,i]=float(x)
 e,V=np.linalg.eigh(rn);v=V[:,-1];v/=v.sum(); x0=iv.matrix([I(x) for x in [*v,e[-1]]]);rad=I('1e-10');box=iv.matrix([x+iv.mpf([-1,1])*rad for x in x0]);
 def jac(x):
  J=iv.matrix(n+1)
  for i in range(n):
   for j in range(n):J[i,j]=R[i,j]-(x[n] if i==j else 0)
   J[i,n]=-x[i];J[n,i]=1
  return J
 def fun(x):return iv.matrix([sum(R[i,j]*x[j] for j in range(n))-x[n]*x[i] for i in range(n)]+[sum(x[i] for i in range(n))-1])
 J0=jac(x0); C=iv.matrix(np.linalg.inv(np.array([[mid(J0[i,j]) for j in range(n+1)] for i in range(n+1)])).tolist()); E=iv.eye(n+1)-C*jac(box); correction=C*fun(x0); q=max(sum(mag(E[i,j]) for j in range(n+1)).b for i in range(n+1)); bound=max(mag(x).b for x in correction)+q*rad
 assert bound.b<rad.a and q.b<1 and all(box[i].a>0 for i in range(n))
 # M=-Jacobian except last row; derivative solves M dv= A^T dr with sum dv=0
 M=-jac(box)
 for j in range(n):M[n,j]=1
 A=iv.matrix(m,n); h=[]; gamma=I(c['gamma']);mu=I(c['mu'])
 if 'epsilon' in c:g=[1/iv.sqrt(1-I(c['epsilon'])*(i//4+1)) for i in range(n)]
 else:g=[I(x) for x in c['g']]
 for k,(i,j) in enumerate(edges):
  A[k,i]=box[j];A[k,j]=box[i];h.append((g[i]*g[j]*box[i]*box[j])**gamma)
 total=sum(h);h=[x/total for x in h]; D=[gamma*h[k]/(box[i]*box[j]) for k,(i,j) in enumerate(edges)]
 # H derivative = diag(D) A - h (D^T A)
 DA=iv.matrix(m,n); sums=[sum(D[k]*A[k,j] for k in range(m)) for j in range(n)]
 for k in range(m):
  for j in range(n):DA[k,j]=D[k]*A[k,j]-h[k]*sums[j]
 K=A.T*DA; M2=iv.matrix(M)
 for i in range(n):
  for j in range(n):M2[i,j]+=mu/(1-mu)*K[i,j]
 d=det(M2)/det(M); assert 0 not in d
 return dict(uniform=uniform,epsilon=c.get('epsilon'),gamma=c['gamma'],mu=c['mu'],n=n,det_interval=str(d),sign=1 if d.a>0 else -1,contraction=str(q),inclusion_bound=str(bound),radius=str(rad),min_v_lower=str(min(box[i].a for i in range(n))),rational_edges=[str(x) for x in r])

def main():
 src=P/'injectivity_certification_results.json'; data=json.loads(src.read_text());out=[]
 for c in [data['extreme'],*data['canonical']]:
  for uniform in [True,False]:
   a=certify(c,uniform);out.append(a);print(a['n'],a['epsilon'],uniform,a['det_interval'],flush=True)
   (P/'injectivity_interval_results.json').write_text(json.dumps(dict(source_sha256=hashlib.sha256(src.read_bytes()).hexdigest(),interval_dps=60,cases=out),indent=2))
if __name__=='__main__':main()
