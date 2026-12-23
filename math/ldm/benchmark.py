"""Locked development protocol: separate seeds, exact utility, one query maximum."""
import json, random, sys
from pathlib import Path
from fractions import Fraction as F
from decision import *

def run():
    training=list(generate(1801,160))
    weights={k:train(training,k=="structural") for k in ("structural","raw")}
    results={}
    for label,seed,shift in (("iid",2801,False),("permuted",2801,True)):
        stats={}
        invariance=0
        learned_invariance=0
        for i,s in enumerate(generate(seed,200,shift)):
            oracle=solve(s)
            # Per-prior optimal deterministic policy; clairvoyant state not supplied.
            best=[max(values(s,p)[j] for p in policies(s)) for j in range(len(s.beliefs))]
            qset=s.eligible()
            methods={"exact_robust":oracle,"exact_nominal":solve(s,"nominal"),
                     "exact_minimax_regret":minimax_regret(s),
                     "no_query":solve(s,allowed=set()),
                     "entropy_top1":solve(s,allowed={max(qset,key=lambda q:(information(s,q),q.name)).name}),
                     "random_top1":solve(s,allowed={random.Random(seed+i).choice(sorted(qset,key=lambda q:q.name)).name}),
                     "covariance_top1":solve(s,allowed={max(qset,key=lambda q:(covariance(s,q)-q.cost,q.name)).name}),
                     "learned_raw_top1":learned(s,weights["raw"],False),
                     "learned_structural_top1":learned(s,weights["structural"],True)}
            transformed=permute(s,[3,0,2,1])
            invariance+=solve(transformed)[:2]==oracle[:2]
            learned_invariance+=learned(transformed,weights["structural"],True)[:2]==methods["learned_structural_top1"][:2]
            for name,(p,v,n) in methods.items():
                d=stats.setdefault(name,[F(0),F(0),F(0),F(0),0,0])
                d[0]+=min(v); d[1]+=sum(v)/len(v); d[2]+=min(oracle[1])-min(v)
                d[3]+=max(a-b for a,b in zip(best,v)); d[4]+=n; d[5]+=p.query is not None
        results[label]={"cases":200,"exact_permutation_matches":invariance,"learned_structural_permutation_matches":learned_invariance,
                        "methods":{k:dict(zip(("worst_utility","mean_utility","robust_gap",
                          "max_prior_regret","candidate_evaluations","query_rate"),
                          (round(float(v)/200,8) for v in d))) for k,d in stats.items()}}
    return {"status":"DEVELOPMENT_ONLY","train_seed":1801,"train_cases":160,
            "weights":weights,"results":results,"python":sys.version.split()[0],
            "cost_scope":"candidate evaluations only; feature and training costs excluded"}

if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
