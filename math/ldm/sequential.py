"""Finite two-query, fixed-model maximin reference; exact Fraction arithmetic."""
from fractions import Fraction as F
from itertools import product, permutations
from decision import DecisionState, Query, solve

def dot(w,u):
    return sum((F(a)*b for a,b in zip(w,u)),F(0))

def branch(weights,q,y):
    return tuple(tuple(w*(l if y else 1-l) for w,l in zip(b,q.likelihood)) for b in weights)

def terminal(s,weights):
    return [(tuple(dot(b,u) for b in weights),("stop",a)) for a,u in zip(s.actions,s.utility)]

def prune(rows):
    # Preserve one representative of every nondominated vector. Ties not policy IDs.
    unique={}
    for v,p in rows:
        unique.setdefault(v,p)
    return [(v,p) for v,p in unique.items() if not any(
        v!=w and all(a<=b for a,b in zip(v,w)) for w in unique)]

def frontier(s,weights,remaining,budget,depth,*,pruning=True,stats=None,schedule=None,first=None):
    rows=terminal(s,weights)
    if depth and schedule!=():
        for q in remaining:
            if (first is not None and q.name!=first) or q.cost>budget or (schedule is not None and q.name!=schedule[0]):
                continue
            rest=tuple(x for x in remaining if x.name!=q.name)
            child=[frontier(s,branch(weights,q,y),rest,budget-q.cost,depth-1,
                            pruning=pruning,stats=stats,
                            schedule=None if schedule is None else schedule[1:]) for y in (0,1)]
            for (v0,p0),(v1,p1) in product(*child):
                v=tuple(a+b-q.cost*sum(w) for a,b,w in zip(v0,v1,weights))
                rows.append((v,("query",q.name,p0,p1)))
    if stats is not None:
        stats["generated"]+=len(rows)
    keep=prune(rows) if pruning else rows
    if stats is not None:
        stats["retained"]+=len(keep)
    return keep

def optimum(s,depth=2,pruning=True,schedule=None,first=None):
    stats={"generated":0,"retained":0}
    rows=frontier(s,s.beliefs,s.queries,s.budget,depth,pruning=pruning,stats=stats,schedule=schedule,first=first)
    v,p=max(rows,key=lambda vp:min(vp[0]))
    return min(v),v,p,stats

def evaluate(s,policy,depth=2):
    """Independent path-probability evaluation, also checks budget/no repeat."""
    def per_world(p,i,budget,used,left):
        if p[0]=="stop":
            return F(s.utility[s.actions.index(p[1])][i])
        if p[0]!="query" or p[1] in used or left<=0:
            raise ValueError("invalid or repeated query")
        q=next((q for q in s.queries if q.name==p[1]),None)
        if q is None: raise ValueError("unknown query")
        if q.cost>budget:
            raise ValueError("budget exceeded")
        l=q.likelihood[i]
        return -q.cost+(1-l)*per_world(p[2],i,budget-q.cost,used|{q.name},left-1)+l*per_world(p[3],i,budget-q.cost,used|{q.name},left-1)
    u=tuple(per_world(policy,i,s.budget,set(),depth) for i in range(len(s.worlds)))
    return tuple(dot(b,u) for b in s.beliefs)

def fixed_schedule(s):
    # Fixed order of queries, optional early stop on each branch.
    seqs=[()]+[(q.name,) for q in s.queries]+list(permutations((q.name for q in s.queries),2))
    return max((optimum(s,schedule=seq) for seq in seqs),key=lambda x:x[0])

def myopic_then_lookahead(s):
    p,v,_=solve(s)
    if p.query is None:
        return min(v)
    # Stronger than ordinary greedy: exact adaptive continuation after the greedy first choice.
    return optimum(s,first=p.query)[0]

def rectangular_one_step(s,q):
    # Restricted fixture: same observation marginal under each model.
    gains=[]
    for y in (0,1):
        w=branch(s.beliefs,q,y)
        masses=tuple(sum(b) for b in w)
        if len(set(masses))!=1:
            raise ValueError("common marginal required")
        gains.append(max(min(v) for v,_ in terminal(s,w)))
    return sum(gains)-q.cost
