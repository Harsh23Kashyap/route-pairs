import json,sys
from pathlib import Path
from itertools import combinations
from solve import solve,greedy,lower_bound,universe

def main():
    c=json.loads(Path('cohort.json').read_text());rows=[]
    for s in c['services']:
        n=len(s['routes']);optimal=solve(n);g=greedy(n);pairs=list(combinations(range(n),2)) if n>1 else [(0,)]
        project=lambda plan:[[s['routes'][i]['id'] for i in scenario] for scenario in plan]
        rows.append({'service':s['service'],'routes':s['routes'],'route_count':n,'pair_count':n*(n-1)//2,'optimal_tests':len(optimal),'lower_bound':lower_bound(n),'optimal_plan':project(optimal),'greedy_tests':len(g),'greedy_plan':project(g),'pair_control_tests':len(pairs),'pair_control_plan':project(pairs),'single_route_tests':n,'single_route_plan':project([(i,) for i in range(n)]),'single_route_pair_coverage':0})
    summary={'services':len(rows),'non_password_instances':sum(r['route_count'] for r in rows),'pairs_to_cover':sum(r['pair_count'] for r in rows),'optimal_tests':sum(r['optimal_tests'] for r in rows),'greedy_tests':sum(r['greedy_tests'] for r in rows),'pair_control_tests':sum(r['pair_control_tests'] for r in rows),'single_route_tests':sum(r['single_route_tests'] for r in rows),'all_optima_match_independent_bound':all(r['optimal_tests']==r['lower_bound'] for r in rows),'interpretation':'Planning sizes and combinatorial guarantees only; no real account tests, vulnerability discovery or current service safety claim.'}
    out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=False);(out/'analysis.json').write_text(json.dumps({'summary':summary,'services':rows},indent=2)+'\n');print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
