import json
from fractions import Fraction as Q
from pathlib import Path
P=Path(__file__).parent
cases=json.loads((P/'collision_interval_results.json').read_text())['cases']
cases.append(json.loads((P/'can06_07_col04.json').read_text())['certificate'])
for i,c in enumerate(cases,1):
    a=sorted(map(Q,c['a_rational']))
    b=[tuple(map(Q,s.strip('[]').split(', '))) for s in c['b_intervals']]
    assert len(a)==len(b) and sum(a)==1 and min(a)>0
    assert all(0<l<=h for l,h in b)
    lo=sorted(l for l,h in b); hi=sorted(h for l,h in b)
    gap=max(max(l-x,x-h,Q(0)) for x,l,h in zip(a,lo,hi))
    assert gap>0
    print(f'COL{i:02d}: exact separation >= {gap} (approx {float(gap):.9g})')
