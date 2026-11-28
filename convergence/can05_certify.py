import json
from pathlib import Path
import numpy as np
from injectivity_interval_certificate import certify
P=Path(__file__).parent
out=[]
for a in json.loads((P/'can05_block_results.json').read_text()):
    if a['epsilon']==.165 and a.get('tests'):
        c=dict(g=np.repeat((1-.165*np.arange(1,7))**(-.5),4).tolist(),r=a['tests'][0]['r'],epsilon=.165,gamma=a['gamma'],mu=.2)
        out.append(certify(c,False))
(P/'can05_interval_results.json').write_text(json.dumps(out,indent=2))
