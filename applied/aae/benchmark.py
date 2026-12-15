"""Run from this directory: python benchmark.py."""
from engine import *
from random import Random
from time import perf_counter

def valid(rows,v,p):
    return all(sum(x*y for x,y in zip(r,v))%p==0 for r in rows)

def run():
    rng=Random(42); t=perf_counter(); checks=0
    for p,n,expected in [(2,4,67),(3,3,28)]:
        a=list(architectures(n,p))
        assert len(a)==len(set(a))==expected
        assert all(rref(r,n,p)[0]==r for r in a)
        checks+=1
    for p in (2,3,5):
        for _ in range(50):
            n=4
            C=[tuple(rng.randrange(p) for _ in range(n)) for _ in range(2)]
            P=[tuple(rng.randrange(p) for _ in range(n))]
            allv=list(product(range(p),repeat=n))
            k=[v for v in allv if valid(C,v,p)]
            assert set(vectors(kernel(C,n,p),n,p))==set(k)
            assert set(vectors(blind(C,P,n,p),n,p))=={v for v in k if valid(P,v,p)}
            assert compile_change(C,n,p,0,1)==min((v for v in k if v[0]==1),key=lambda v:(sum(x!=0 for x in v),v),default=None)
            candidates=[(rng.randrange(1,10),tuple(rng.randrange(p) for _ in range(n))) for _ in range(6)]
            chosen=sensors(C,P,candidates,n,p)
            costs=[]
            for m in range(7):
                for J in combinations(range(6),m):
                    if not any(any(v) and valid([*C,*P,*[candidates[j][1] for j in J]],v,p) for v in k):
                        costs.append(sum(candidates[j][0] for j in J))
            assert (None if chosen is None else sum(candidates[j][0] for j in chosen))==min(costs,default=None)
            checks+=4
    print(f"{checks} grouped assertions passed; {perf_counter()-t:.3f}s")
if __name__=="__main__": run()
