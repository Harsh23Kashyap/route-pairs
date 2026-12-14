"""Independent explicit-set coverage and degree-incidence lower-bound proof."""
from pathlib import Path
from itertools import combinations
from fractions import Fraction
import json,math,sys,hashlib,csv

def main():
    c=json.loads(Path('cohort.json').read_text());a=json.loads((Path(sys.argv[1])/'analysis.json').read_text());total=0
    for source,r in zip(c['services'],a['services']):
        assert source['service']==r['service'] and source['routes']==r['routes'];ids=[x['id'] for x in source['routes']];n=len(ids);pairs={frozenset(x) for x in combinations(ids,2)};required_degrees=(n-1+1)//2;bound=1 if n<3 else (n*required_degrees+2)//3
        for name in ['optimal','greedy','pair_control','single_route']:
            plan=r[name+'_plan'];vertices=set();covered=set()
            for case in plan:
                assert 1<=len(case)<=3 and len(set(case))==len(case) and set(case)<=set(ids);vertices.update(case);covered.update(frozenset(x) for x in combinations(case,2));total+=1
            assert vertices==set(ids)
            if name!='single_route':assert covered==pairs
            else:assert not covered
            assert r[name+'_tests']==len(plan)
        assert len(r['optimal_plan'])==bound==r['lower_bound']
    for name,h in c['source_sha256'].items():assert hashlib.sha256((Path('data/source')/name).read_bytes()).hexdigest()==h
    with Path('data/source/ongoing-access-testing.csv').open(newline='') as f:tests=list(csv.DictReader(f))
    counts={'historical_success_routes':sum(r['Ongoing access attack successful?']=='Y' for r in tests),'historical_success_services':len({r['Service'] for r in tests if r['Ongoing access attack successful?']=='Y'})};assert counts=={'historical_success_routes':25,'historical_success_services':14}
    proof={'services_checked':20,'scenario_rows_checked':total,'all_vertex_and_pair_covers_verified':True,'all_optima_match_independent_degree_incidence_bound':True,'source_checksums_unchanged':True,'historical_counts':counts,'passed':True};(Path(sys.argv[1])/'independent-check.json').write_text(json.dumps(proof,indent=2)+'\n');print(json.dumps(proof))
if __name__=='__main__':main()
