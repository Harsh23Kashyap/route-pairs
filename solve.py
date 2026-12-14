"""Exact finite set cover for route-instance and pair planning."""
from itertools import combinations
from math import ceil

def universe(n):return [(i,) for i in range(n)]+list(combinations(range(n),2))
def candidates(n):return [c for size in range(min(3,n),0,-1) for c in combinations(range(n),size)]
def mask_for(scenario,features):
    chosen=set(scenario);return sum(1<<i for i,f in enumerate(features) if set(f)<=chosen)
def lower_bound(n):
    if n<=2:return 1
    return ceil(n*ceil((n-1)/2)/3)
def solve(n):
    features=universe(n);items=candidates(n);masks=[mask_for(c,features) for c in items];goal=(1<<len(features))-1;containing=[[i for i,m in enumerate(masks) if m&(1<<b)] for b in range(len(features))]
    def search(covered,remaining,selected):
        if covered==goal:return selected
        if remaining==0:return None
        missing=goal^covered;max_gain=max((m&missing).bit_count() for m in masks)
        if missing.bit_count()>remaining*max_gain:return None
        bit=min((b for b in range(len(features)) if missing&(1<<b)),key=lambda b:len(containing[b]))
        options=sorted(containing[bit],key=lambda i:(-(masks[i]&missing).bit_count(),i))
        for i in options:
            found=search(covered|masks[i],remaining-1,selected+[i])
            if found is not None:return found
        return None
    for budget in range(lower_bound(n),len(features)+1):
        selected=search(0,budget,[])
        if selected is not None:return [items[i] for i in selected]
    raise AssertionError('No cover')
def greedy(n):
    features=universe(n);items=candidates(n);masks=[mask_for(c,features) for c in items];goal=(1<<len(features))-1;covered=0;selected=[]
    while covered!=goal:
        i=max(range(len(items)),key=lambda i:((masks[i]&~covered).bit_count(),-i));assert masks[i]&~covered;selected.append(items[i]);covered|=masks[i]
    return selected
