from pathlib import Path
import json,hashlib
p=Path(__file__).parent;c=json.loads((p/'cohort.json').read_text());a=json.loads((p/'results/first/analysis.json').read_text());templates={}
for row in a['services']:
    n=row['route_count'];ids=[r['id'] for r in row['routes']]
    if str(n) not in templates:templates[str(n)]={k:[[ids.index(i) for i in s] for s in row[k+'_plan']] for k in ['optimal','greedy','pair_control','single_route']}
assert set(templates)=={str(i) for i in range(1,8)}
d={'analysis':a,'templates':templates,'source_sha256':c['source_sha256'],'ambiguous_variant_groups':c['ambiguous_variant_groups'],'source_doi':'https://doi.org/10.5281/zenodo.22710708','source_period':'June–August2025','protocol_commit':'7823435','seal_commit':'08ee207','scenario_limit':3}
raw=json.dumps(d,separators=(',',':')).encode();(p/'website/study.json').write_bytes(raw);(p/'website/manifest.json').write_text(json.dumps({'study.json':hashlib.sha256(raw).hexdigest()})+'\n');print(len(a['services']),'inventories;7validatedtemplates')
