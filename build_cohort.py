import csv,json,hashlib
from collections import Counter,defaultdict
from pathlib import Path
P=Path(__file__).parent
EXPECTED={'access-route-discovery.csv':'9ed1be45b70b5ddbe4229cd8e96bca9db44a8c5b555655f3d5cb83dc50d975b7','ongoing-access-testing.csv':'942cca009d8510602b9fcb1d60fbf0b45e1efc3503aecc65ae8632296e809c36'}
ALIASES={'Password':'AR1','1 time challenge to primary contact':'AR2','1 time challenge to alternate contact(s)':'AR3','1 time challenge to external device':'AR4','SSO access with any contact':'AR5','SSO access with primary contact':'AR6','SSO access with alternate contact':'AR7','Passkey':'AR8','Saved Bearer Token':'AR9','Recovery Code':'AR10','Old password':'AR11'}
TEST_ALIASES={'1 time challenge to primary contact':'AR2','1 time challenge to alternate contact':'AR3','1 time challenge to external contact':'AR4','SSO access with any account':'AR5','SSO access with primary contact':'AR6','SSO access with alternate contact':'AR7','Passkey access':'AR8','Saved bearer token access':'AR9','Recovery code access':'AR10','Old password access':'AR11'}

def build():
    for name,h in EXPECTED.items():assert hashlib.sha256((P/'data/source'/name).read_bytes()).hexdigest()==h
    with (P/'data/source/access-route-discovery.csv').open(newline='') as f:discovery=list(csv.DictReader(f))
    with (P/'data/source/ongoing-access-testing.csv').open(newline='') as f:tests=list(csv.DictReader(f))
    assert len(discovery)==97 and len(tests)==75
    services={};allrows=[];counts=Counter()
    for i,row in enumerate(discovery,1):
        service=row['Service'];typ=ALIASES[row['AR For Paper']];record={'id':f'D{i:03d}','source_record':i,'service':service,'type':typ,'raw_route':row['Access Route'],'raw_paper_route':row['AR For Paper']}
        allrows.append(record)
        if typ!='AR1':services.setdefault(service,[]).append(record);counts[(service,typ)]+=1
    testcounts=Counter();context=[]
    for i,row in enumerate(tests,1):
        raw=row['Service'];service='wikipedia.com' if raw=='wikipedia.org' else raw;typ=TEST_ALIASES[row['Access Route Type']];testcounts[(service,typ)]+=1;context.append({'id':f'T{i:03d}','raw_service':raw,'service':service,'type':typ,'source_outcome':row['Ongoing access attack successful?'],'raw_fields':row})
    assert counts==testcounts
    ambiguous=[{'service':s,'type':t,'discovery_count':n,'matching_test_count':testcounts[(s,t)],'policy':'Group-level multiset reconciliation only; no guessed one-to-one variant link'} for (s,t),n in counts.items() if n>1]
    return {'kind':'Historical source inventory for abstract owned-system test planning; not new security observations','source_sha256':EXPECTED,'services':[{'service':s,'routes':routes} for s,routes in services.items()],'all_discovery':allrows,'historical_tests':context,'aliases':{'discovery_to_type':ALIASES,'testing_to_type':TEST_ALIASES,'service':{'wikipedia.org':'wikipedia.com'}},'ambiguous_variant_groups':ambiguous,'scenario_size_limit':3,'scope':'Cover route instances and unordered route pairs; does not certify security or higher-order behavior.'}
if __name__=='__main__':
    c=build();(P/'cohort.json').write_text(json.dumps(c,indent=2)+'\n');print('Input preflight:',len(c['services']),'services,',sum(len(s['routes']) for s in c['services']),'non-password instances;',len(c['ambiguous_variant_groups']),'ambiguous variant groups')
