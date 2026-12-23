"""Exact finite action--observation planner: fixed model index, rational kernels."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product

@dataclass(frozen=True)
class Action:
    name: str
    kind: str  # observe (identity transition) or intervene (stipulated transition)
    cost: int  # pathwise resource budget, distinct from utility

@dataclass(frozen=True)
class Model:
    name: str
    prior: tuple
    terminal: tuple
    kernels: tuple  # action x state x (next_state, observation, probability, reward)

@dataclass(frozen=True)
class Problem:
    states: tuple
    observations: tuple
    actions: tuple
    models: tuple
    budget: int
    discount: F=F(1)
    allow_stop: bool=True

    def __post_init__(self):
        n=len(self.states)
        if not n or not self.models or not self.actions or not self.observations:
            raise ValueError("empty problem")
        for seq in (self.states,self.observations,tuple(a.name for a in self.actions),
                    tuple(m.name for m in self.models)):
            if len(set(seq))!=len(seq): raise ValueError("duplicate label")
        if type(self.budget)!=int or self.budget<0 or type(self.discount) not in (F,int) or not 0<=self.discount<=1:
            raise ValueError("invalid budget or discount")
        for a in self.actions:
            if a.kind not in ("observe","intervene") or type(a.cost)!=int or a.cost<0:
                raise ValueError("invalid action")
        for m in self.models:
            if len(m.prior)!=n or len(m.terminal)!=n or len(m.kernels)!=len(self.actions):
                raise ValueError("model dimension")
            if any(type(x) not in (F,int) for x in m.prior+m.terminal) or min(m.prior)<0 or sum(m.prior)!=1:
                raise ValueError("invalid prior/utility")
            for a,k in zip(self.actions,m.kernels):
                if len(k)!=n: raise ValueError("kernel dimension")
                for i,row in enumerate(k):
                    if not row or sum(e[2] for e in row)!=1: raise ValueError("nonstochastic row")
                    for j,o,p,r in row:
                        if type(j)!=int or not 0<=j<n or o not in self.observations or type(p) not in (int,F) or not 0<=p<=1 or type(r) not in (int,F):
                            raise ValueError("invalid kernel edge")
                        if a.kind=="observe" and p and i!=j: raise ValueError("observation changes state")

def masses(problem, weights, ai):
    """Joint mass of observations and next states, immediate utility by fixed model."""
    n=len(problem.states)
    branches={o:[[F(0)]*n for _ in problem.models] for o in problem.observations}
    reward=[F(0)]*len(problem.models)
    for h,(m,b) in enumerate(zip(problem.models,weights)):
        for i,w in enumerate(b):
            for j,o,p,r in m.kernels[ai][i]:
                v=w*p
                branches[o][h][j]+=v
                reward[h]+=v*r
    return tuple(reward),{o:tuple(tuple(b) for b in bs) for o,bs in branches.items()}

def dot(w,u): return sum((F(a)*b for a,b in zip(w,u)),F(0))

def pareto(rows):
    seen={}
    for v,p in rows: seen.setdefault(v,p)
    return [(v,p) for v,p in seen.items() if not any(
        v!=w and all(a<=b for a,b in zip(v,w)) for w in seen)]

def enumerate_vectors(problem,weights,budget,depth,prune=True,stats=None,allowed=None):
    terminal=(tuple(dot(b,m.terminal) for b,m in zip(weights,problem.models)),("stop",))
    if depth==0: return [terminal]
    rows=[terminal] if problem.allow_stop else []
    for ai,a in enumerate(problem.actions):
        if a.cost>budget or (allowed is not None and a.name not in allowed): continue
        reward,children=masses(problem,weights,ai)
        sub=[]
        for o,w in children.items():
            if not any(sum(b) for b in w):
                sub.append([(tuple(F(0) for _ in problem.models),("impossible",))])
            else:
                sub.append(enumerate_vectors(problem,w,budget-a.cost,depth-1,prune,stats,allowed))
        for choices in product(*sub):
            v=tuple(r+problem.discount*sum(x[0][i] for x in choices) for i,r in enumerate(reward))
            policy=("act",a.name,tuple((o,x[1]) for o,x in zip(children,choices)))
            rows.append((v,policy))
    if not rows:
        return []  # required horizon infeasible at this budget
    if stats is not None: stats["generated"]+=len(rows)
    return pareto(rows) if prune else rows

def solve(problem,horizon,mode="robust",prune=True,allowed=None):
    if type(horizon)!=int or horizon<0: raise ValueError("invalid horizon")
    if mode not in ("robust","nominal"): raise ValueError("invalid objective")
    score=min if mode=="robust" else lambda v:sum(v)/len(v)
    stats={"generated":0}
    rows=enumerate_vectors(problem,tuple(tuple(map(F,m.prior)) for m in problem.models),
                           problem.budget,horizon,prune,stats,allowed)
    if not rows: raise ValueError("no feasible policy")
    v,p=max(rows,key=lambda vp:score(vp[0]))
    return {"score":score(v),"values":v,"policy":p,"generated":stats["generated"]}

def evaluate(problem,policy,horizon):
    """Separate recursive per-state policy evaluation, not belief propagation."""
    def value(m,i,p,budget,depth):
        if p[0]=="stop":
            if depth and not problem.allow_stop: raise ValueError("early stop")
            return F(m.terminal[i])
        if p[0]!="act" or depth<=0: raise ValueError("illegal or reachable impossible node")
        ai=next((j for j,a in enumerate(problem.actions) if a.name==p[1]),None)
        if ai is None or problem.actions[ai].cost>budget: raise ValueError("invalid action/budget")
        branches=dict(p[2])
        if len(branches)!=len(p[2]) or set(branches)!=set(problem.observations): raise ValueError("invalid branches")
        return sum(prob*(r+problem.discount*value(m,j,branches[o],budget-problem.actions[ai].cost,depth-1))
                   for j,o,prob,r in m.kernels[ai][i] if prob)
    return tuple(sum(w*value(m,i,policy,problem.budget,horizon) for i,w in enumerate(m.prior) if w)
                 for m in problem.models)

def readout(problem,action_names):
    """Exact distribution over open-loop observation sequences per named model."""
    if sum(next(a.cost for a in problem.actions if a.name==name) for name in action_names)>problem.budget:
        raise ValueError("budget exceeded")
    hist={():tuple(tuple(map(F,m.prior)) for m in problem.models)}
    for name in action_names:
        ai=next(i for i,a in enumerate(problem.actions) if a.name==name)
        hist={h+(o,):b for h,w in hist.items() for o,b in masses(problem,w,ai)[1].items()}
    return tuple({h:sum(b[i]) for h,b in hist.items() if sum(b[i])} for i in range(len(problem.models)))

def tv(a,b):
    return sum(abs(a.get(x,0)-b.get(x,0)) for x in a.keys()|b.keys())/2
