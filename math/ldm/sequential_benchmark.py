"""Development fixtures, not independent held-out data."""
from fractions import Fraction as F
from itertools import product
import json,random
from decision import DecisionState,Query
from sequential import *

def binary_util(worlds,target):
    return tuple(tuple(F(1) if target(w)==a else F(-1) for w in worlds) for a in (0,1))+((F(0),)*len(worlds),)

def parity(cost=F(1,20),reliability=F(1),ambiguous=False):
    # Each bit individually independent of XOR. Model set varies sensor reliability through a hidden mode.
    worlds=tuple(product(range(2),repeat=3)) # two bits + mode
    beliefs=tuple(tuple(F(1,4) if w[2]==m else F(0) for w in worlds) for m in ((0,1) if ambiguous else (0,)))
    def likelihood(w,k):
        r=reliability if w[2]==0 else F(9,10)*reliability+F(1,20)
        return r if w[k] else 1-r
    queries=tuple(Query(str(k),tuple(likelihood(w,k) for w in worlds),cost) for k in (0,1))
    return DecisionState(worlds,beliefs,("0","1","defer"),binary_util(worlds,lambda w:w[0]^w[1]),queries,2*cost)

def adaptive(cost=F(1,20),reliability=F(1),p=F(1,2)):
    worlds=tuple(product(range(2),repeat=2)) # context, target
    beliefs=tuple(tuple((x if c else 1-x)/2 for c,t in worlds) for x in (p,1-p))
    queries=[Query("context",tuple(F(c) for c,t in worlds),cost)]
    for k in (0,1):
        queries.append(Query(str(k),tuple((reliability if t else 1-reliability) if c==k else F(1,2) for c,t in worlds),cost))
    return DecisionState(worlds,beliefs,("0","1","defer"),binary_util(worlds,lambda w:w[1]),tuple(queries),2*cost)

def calibration():
    # Fixed unknown sensor polarity h; exact calibration reveals h, measurement reveals t XOR h.
    worlds=tuple(product(range(2),repeat=2))
    beliefs=tuple(tuple(F(1,2) if h==m else F(0) for t,h in worlds) for m in (0,1))
    queries=(Query("calibrate",tuple(F(h) for t,h in worlds),F(1,20)),
             Query("measure",tuple(F(t^h) for t,h in worlds),F(1,20)))
    return DecisionState(worlds,beliefs,("0","1","defer"),binary_util(worlds,lambda w:w[0]),queries,F(1,10))

def model_switch():
    worlds=tuple(product(range(2),repeat=2)) # observation, target
    beliefs=((F(1,2),F(0),F(1,4),F(1,4)),(F(1,4),F(1,4),F(0),F(1,2)))
    q=Query("context",tuple(F(c) for c,t in worlds),F(1,10))
    return DecisionState(worlds,beliefs,("0","1","defer"),binary_util(worlds,lambda w:w[1]),(q,),F(1,10))

def summarize(s):
    best=optimum(s)
    ref=optimum(s,pruning=False)
    assert best[0]==ref[0]
    assert evaluate(s,best[2])==best[1]
    return {"exact":str(best[0]),"one_step":str(optimum(s,depth=1)[0]),
            "fixed_schedule":str(fixed_schedule(s)[0]),"myopic_first":str(myopic_then_lookahead(s)),
            "no_query":str(optimum(s,depth=0)[0]),"policy":best[2],"model_values":tuple(map(str,best[1])),
            "generated_pruned":best[3]["generated"],"generated_unpruned":ref[3]["generated"]}

def run():
    r=random.Random(2202)
    fixtures={k:summarize(s) for k,s in [
        ("xor",parity()),("xor_costly",parity(F(3,5))),("adaptive_context",adaptive()),
        ("fixed_model",model_switch()),("calibration",calibration())]}
    fixtures["fixed_model"]["branchwise_rectangular_value"]=str(rectangular_one_step(model_switch(),model_switch().queries[0]))
    aggregates={}
    for name,gen in [("parity_noisy",lambda:parity(F(r.randint(1,6),20),F(r.randint(7,10),10),True)),
                     ("context_noisy",lambda:adaptive(F(r.randint(1,6),20),F(r.randint(7,10),10),F(r.randint(2,5),10)))]:
        rows=[summarize(gen()) for i in range(24)]
        aggregates[name]={"cases":len(rows),"oracle_matches":len(rows),
            "strict_adaptive_over_one_step":sum(F(x["exact"])>F(x["one_step"]) for x in rows),
            "strict_adaptive_over_fixed":sum(F(x["exact"])>F(x["fixed_schedule"]) for x in rows),
            "mean_gap_myopic":str(sum(F(x["exact"])-F(x["myopic_first"]) for x in rows)/len(rows)),
            "mean_gap_fixed":str(sum(F(x["exact"])-F(x["fixed_schedule"]) for x in rows)/len(rows)),
            "generated_pruned":sum(x["generated_pruned"] for x in rows),
            "generated_unpruned":sum(x["generated_unpruned"] for x in rows)}
    return {"scope":"development only, same author, no training or empirical calibration","seed":2202,"fixtures":fixtures,"families":aggregates}

if __name__=="__main__": print(json.dumps(run(),indent=2,sort_keys=True))
