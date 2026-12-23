"""LDM-01: finite, one-query decision states. Exact reference, no external deps."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
import math
import random

@dataclass(frozen=True)
class Query:
    name: str
    likelihood: tuple  # P(y=1 | world)
    cost: F

@dataclass(frozen=True)
class DecisionState:
    worlds: tuple
    beliefs: tuple  # alternative priors, no probability over priors
    actions: tuple  # admissible actions only
    utility: tuple  # action x world
    queries: tuple
    budget: F

    def __post_init__(self):
        n = len(self.worlds)
        scalars = [self.budget, *(x for b in self.beliefs for x in b),
                   *(x for u in self.utility for x in u),
                   *(x for q in self.queries for x in (*q.likelihood,q.cost))]
        if not all(type(x) in (int,F) for x in scalars):
            raise ValueError("exact rational scalars required")
        if not n or len(set(self.worlds)) != n or not self.beliefs:
            raise ValueError("empty/duplicate world or belief set")
        if not self.actions or len(set(self.actions)) != len(self.actions):
            raise ValueError("empty/duplicate action set")
        if len(self.utility) != len(self.actions) or any(len(u) != n for u in self.utility):
            raise ValueError("utility dimensions")
        if any(len(b) != n or sum(b) != 1 or min(b) < 0 for b in self.beliefs):
            raise ValueError("invalid belief")
        if self.budget < 0 or len({q.name for q in self.queries}) != len(self.queries):
            raise ValueError("invalid budget/query IDs")
        if any(q.cost < 0 or len(q.likelihood) != n or
               any(not 0 <= p <= 1 for p in q.likelihood) for q in self.queries):
            raise ValueError("invalid query")

    def eligible(self):
        return tuple(q for q in self.queries if q.cost <= self.budget)

@dataclass(frozen=True)
class Policy:
    query: str | None
    a0: str
    a1: str

def policies(s, allowed=None):
    for a in s.actions:
        yield Policy(None, a, a)
    for q in s.eligible():
        if allowed is None or q.name in allowed:
            for a, b in product(s.actions, repeat=2):
                yield Policy(q.name, a, b)

def values(s, p):
    if p.a0 not in s.actions or p.a1 not in s.actions:
        raise ValueError("inadmissible action")
    u0, u1 = (s.utility[s.actions.index(a)] for a in (p.a0, p.a1))
    if p.query is None:
        if p.a0 != p.a1:
            raise ValueError("unobserved branch")
        payoff = u0
    else:
        q = next((q for q in s.eligible() if q.name == p.query), None)
        if q is None:
            raise ValueError("inadmissible query")
        payoff = tuple((1-l)*a+l*b-q.cost for l,a,b in zip(q.likelihood,u0,u1))
    return tuple(sum((F(w)*x for w,x in zip(b,payoff)),F(0)) for b in s.beliefs)

def solve(s, mode="robust", allowed=None):
    if mode not in ("robust", "nominal"):
        raise ValueError("unknown objective")
    candidates = [(p,values(s,p)) for p in policies(s,allowed)]
    score = min if mode == "robust" else lambda v: sum(v)/len(v)
    # tie-break by semantic IDs, prefer no query; order-independent
    p,v = min(candidates,key=lambda pv:(-score(pv[1]),pv[0].query is not None,
                                         pv[0].query or "",pv[0].a0,pv[0].a1))
    return p,v,len(candidates)

def minimax_regret(s):
    candidates=[(p,values(s,p)) for p in policies(s)]
    best=tuple(max(v[i] for _,v in candidates) for i in range(len(s.beliefs)))
    p,v=min(candidates,key=lambda pv:(max(a-b for a,b in zip(best,pv[1])),
                                     pv[0].query is not None,pv[0].query or "",pv[0].a0,pv[0].a1))
    return p,v,len(candidates)

def posterior(s, q, y):
    if y not in (0,1) or len(q.likelihood)!=len(s.worlds) or any(type(l) not in (int,F) or not 0<=l<=1 for l in q.likelihood):
        raise ValueError("invalid observation kernel")
    weights = []
    for b in s.beliefs:
        z = tuple(w*(l if y else 1-l) for w,l in zip(b,q.likelihood))
        if sum(z):
            weights.append(tuple(F(w)/sum(z) for w in z))
    return tuple(weights)  # zero-likelihood alternatives excluded, no invention

def decision_identification(s):
    """Forced optimal action only when uniquely optimal under every named prior."""
    vs = [(a, values(s,Policy(None,a,a))) for a in s.actions]
    winners = [set(a for a,v in vs if v[i] == max(w[i] for _,w in vs))
               for i in range(len(s.beliefs))]
    union = set.union(*winners)
    return ("FORCED" if len(union)==1 else "UNDERDETERMINED", sorted(union))

def entropy(p):
    return -sum(float(x)*math.log2(float(x)) for x in p if x)

def information(s,q):
    b = tuple(F(sum(x))/len(s.beliefs) for x in zip(*s.beliefs))
    py = sum(w*l for w,l in zip(b,q.likelihood))
    return entropy((py,1-py))-sum(float(w)*entropy((l,1-l)) for w,l in zip(b,q.likelihood))

def covariance(s,q):
    """Cheap invariant utility-contrast feature, not a sufficient abstraction."""
    b = tuple(F(sum(x))/len(s.beliefs) for x in zip(*s.beliefs))
    lbar = sum(w*l for w,l in zip(b,q.likelihood))
    return max(abs(sum(w*(l-lbar)*(a-c) for w,l,a,c in zip(b,q.likelihood,u,v)))
               for u in s.utility for v in s.utility)

def features(s,q,structural):
    if structural:
        c=float(covariance(s,q))
        return (1., c, float(q.cost), c*c, c*float(q.cost))
    # deliberately order-sensitive control, same training target; dimension fixed
    return (1., *(float(l) for l in q.likelihood), float(q.cost))

def train(states, structural):
    """Linear regression, full batch GD, teacher = exact robust query-only score.
    Train only on training states; no probability predictions."""
    rows=[]
    for s in states:
        for q in s.eligible():
            val=max(min(values(s,Policy(q.name,a,b))) for a,b in product(s.actions,repeat=2))
            base=min(solve(s,allowed=set())[1])
            rows.append((features(s,q,structural),float(val-base)))
    if not rows or len({len(x) for x,_ in rows}) != 1:
        raise ValueError("training requires nonempty fixed-width feature rows")
    w=[0.]*len(rows[0][0])
    for _ in range(400):
        grad=[0.]*len(w)
        for x,y in rows:
            err=sum(a*b for a,b in zip(w,x))-y
            for i,z in enumerate(x): grad[i]+=err*z
        w=[a-.15*(g/len(rows)+.001*a) for a,g in zip(w,grad)]
    return w

def learned(s,w,structural):
    if not s.eligible():
        return solve(s,allowed=set())
    if any(len(w)!=len(features(s,q,structural)) for q in s.eligible()):
        raise ValueError("ranker feature width mismatch")
    q=max(s.eligible(),key=lambda q:(sum(a*b for a,b in zip(w,features(s,q,structural))),q.name))
    return solve(s,allowed={q.name})

def generate(seed, count, shifted=False):
    rng=random.Random(seed)
    for i in range(count):
        # Two latent binary variables; only the first affects utility.
        worlds=tuple(product(range(2),repeat=2))
        lo=F(rng.randint(1,5),10); hi=F(rng.randint(5,9),10)
        beliefs=tuple(tuple((p if b else 1-p)/2 for b,n in worlds) for p in (lo,hi))
        penalty=F(rng.randint(1,3),2)
        utility=tuple(tuple(F(1) if b==a else -penalty for b,n in worlds)
                      for a in (0,1))+((F(0),)*4,)
        queries=[]
        for j in range(4):
            kind=j%2
            reliability=F(rng.randint(5,9 if kind==0 else 10),10)
            cost=F(rng.randint(0,4),20)
            queries.append(Query(str(j),tuple(reliability if (b,n)[kind] else 1-reliability
                                               for b,n in worlds),cost))
        s=DecisionState(worlds,beliefs,("left","right","defer"),utility,tuple(queries),F(1,5))
        if shifted:
            order=list(range(4)); random.Random(seed+100000+i).shuffle(order)
            s=permute(s,order)
        yield s

def permute(s, order):
    pick=lambda v: tuple(v[i] for i in order)
    return DecisionState(pick(s.worlds),tuple(map(pick,s.beliefs)),tuple(reversed(s.actions)),
                         tuple(pick(u) for u in reversed(s.utility)),
                         tuple(Query(q.name,pick(q.likelihood),q.cost) for q in reversed(s.queries)),s.budget)
