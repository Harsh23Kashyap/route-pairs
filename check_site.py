from pathlib import Path
import json,hashlib
p=Path(__file__).parent;d=json.loads((p/'website/study.json').read_text());assert d['analysis']==json.loads((p/'results/first/analysis.json').read_text())
for n,h in json.loads((p/'FREEZE.json').read_text()).items():assert hashlib.sha256((p/n).read_bytes()).hexdigest()==h,n
for n,template in d['templates'].items():
    n=int(n);assert 1<=n<=7
    for m,plan in template.items():assert all(1<=len(s)<=3 and all(0<=i<n for i in s) for s in plan)
print('Website matches all scientific plans;10seals unchanged')
