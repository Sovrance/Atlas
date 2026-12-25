"""AAE-06–14 reference modules. Exact arithmetic; explicit bounds for searches."""
from itertools import combinations
try:
    from .engine import *
except ImportError:
    from engine import *


class BudgetExceeded(RuntimeError):
    """Search is incomplete, not infeasible."""


def rank(rows,n,p):
    return len(rref(rows,n,p)[0])


def dot(a,b,p):
    return sum(x*y for x,y in zip(a,b))%p


def mul(A,B,width,p):
    """A times B; output width explicit (also for zero rows)."""
    B=matrix(B,width,p)
    A=matrix(A,len(B),p)
    return tuple(tuple(dot(r,c,p) for c in zip(*B)) if B else (0,)*width for r in A)


def comparison(A,B,n,p):
    A,B=matrix(A,n,p),matrix(B,n,p)
    a,b,u=rank(A,n,p),rank(B,n,p),rank(A+B,n,p)
    return dict(left=a,right=b,intersection=a+b-u,distance=2*u-a-b)


def migration(C,D,T,F,n,m,p):
    """D T = F C: source n, destination m, explicit sector map F."""
    C,D=matrix(C,n,p),matrix(D,m,p)
    T,F=matrix(T,n,p),matrix(F,len(C),p)
    if len(T)!=m or len(F)!=len(D): raise ValueError("migration shape")
    L,R=mul(D,T,n,p),mul(F,C,n,p)
    residual=tuple(tuple((a-b)%p for a,b in zip(l,r)) for l,r in zip(L,R))
    return dict(valid=not any(any(r) for r in residual),residual=residual,
                lost=kernel(C+T,n,p))


def horizon_rows(P,A,n,p,h):
    P,A=matrix(P,n,p),matrix(A,n,p)
    if len(A)!=n or type(h) is not int or h<0: raise ValueError("dynamics shape/horizon")
    out=[]
    for _ in range(h):
        out.extend(P)
        P=mul(P,A,n,p)
    return tuple(out)


def dynamic(C,P,A,n,p,h=None):
    """C x=0 at initial time; require A preserves the domain."""
    C,A=matrix(C,n,p),matrix(A,n,p)
    if len(A)!=n: raise ValueError("square dynamics required")
    if rank(C+mul(C,A,n,p),n,p)!=rank(C,n,p):
        raise ValueError("dynamics does not preserve invariant difference domain")
    P=matrix(P,n,p)
    O=horizon_rows(P,A,n,p,n if h is None else h)
    return dict(blind=kernel(C+O,n,p),observability_rank=rank(C+O,n,p)-rank(C,n,p),
                horizon=n if h is None else h)


def bounded_change(C,n,p,i,delta,limit=100000):
    field(n,p)
    if type(i) is not int or type(delta) is not int or not 0<=i<n or delta%p==0:
        raise ValueError("nonzero requested coordinate change required")
    K=kernel(C,n,p)
    if not any(v[i] for v in K): return None
    if p**len(K)>limit: raise BudgetExceeded("nullspace enumeration limit")
    return min((v for v in vectors(K,n,p) if v[i]==delta%p),
               key=lambda v:(sum(bool(x) for x in v),v))


def synthesize(n,p,check_rank,distance,limit=100000):
    """All labeled check spaces with given rank and kernel minimum support >= distance.
    Zero kernel has infinite distance. Bound total enumerated architectures and vectors.
    """
    field(n,p)
    if type(check_rank) is not int or type(distance) is not int or not 0<=check_rank<=n or distance<1:
        raise ValueError("rank/distance")
    spent=0
    out=[]
    for C in architectures(n,p):
        spent+=1
        if spent>limit: raise BudgetExceeded("architecture enumeration")
        if len(C)!=check_rank: continue
        K=kernel(C,n,p)
        spent+=p**len(K)
        if spent>limit: raise BudgetExceeded("kernel enumeration")
        if all(not any(v) or sum(bool(x) for x in v)>=distance for v in vectors(K,n,p)):
            out.append(C)
    return tuple(out)


def discriminate(A,B,P,Q,C,n,p):
    """Common initial x in ker C. All-time equivalence iff 2n output blocks agree."""
    P,Q=matrix(P,n,p),matrix(Q,n,p)
    if len(P)!=len(Q): raise ValueError("output widths differ")
    OA,OB=horizon_rows(P,A,n,p,2*n),horizon_rows(Q,B,n,p,2*n)
    K=kernel(C,n,p)
    for j,(a,b) in enumerate(zip(OA,OB)):
        d=tuple((x-y)%p for x,y in zip(a,b))
        for v in K:
            if dot(d,v,p):
                return dict(equivalent=False,time=j//len(P),channel=j%len(P),
                            state=v,left=dot(a,v,p),right=dot(b,v,p))
    return dict(equivalent=True,horizon=2*n)


def certificate(C,P,candidates,n,p):
    """Exact replay certificate: choose sensors; include residual blind basis if impossible."""
    C,P=matrix(C,n,p),matrix(P,n,p)
    candidates=tuple((c,matrix([r],n,p)[0]) for c,r in candidates)
    J=sensors(C,P,candidates,n,p)
    allrows=C+P+tuple(r for _,r in candidates)
    return dict(chosen=J,cost=None if J is None else sum(candidates[j][0] for j in J),
                obstruction=kernel(allrows,n,p) if J is None else ())


def verify_certificate(cert,C,P,candidates,n,p,limit=65536):
    """Independent exhaustive subset optimum; verifies rank using ambient vectors
    (limit covers subset-vector checks). Not a scalable proof checker."""
    C,P=matrix(C,n,p),matrix(P,n,p)
    candidates=tuple((c,matrix([r],n,p)[0]) for c,r in candidates)
    if any(type(c) is not int or c<0 for c,_ in candidates): raise ValueError("cost")
    if (2**len(candidates))*p**n>limit: raise BudgetExceeded("certificate replay")
    K=[v for v in product(range(p),repeat=n) if any(v) and all(dot(r,v,p)==0 for r in C+P)]
    feasible=lambda J: all(any(dot(candidates[j][1],v,p) for j in J) for v in K)
    best=min((sum(candidates[j][0] for j in J)
              for k in range(len(candidates)+1) for J in combinations(range(len(candidates)),k)
              if feasible(J)),default=None)
    J=cert.get("chosen")
    if J is None:
        V=cert.get("obstruction",())
        return (best is None and cert.get("cost") is None and bool(V)
                and all(len(v)==n and all(type(x) is int and 0<=x<p for x in v) and any(v) and all(dot(r,v,p)==0 for r in C+P+tuple(r for _,r in candidates)) for v in V))
    if not isinstance(J,(tuple,list)) or any(type(j) is not int or not 0<=j<len(candidates) for j in J) or len(set(J))!=len(J): return False
    return not cert.get("obstruction") and feasible(J) and sum(candidates[j][0] for j in J)==best==cert.get("cost")


def reconstruct(moves,n,p):
    """All invariant rows implied by observed moves, not proof of full reachability."""
    R=rref(moves,n,p)[0]
    return dict(move_span=R,checks=kernel(R,n,p),rank=len(R))


def stabilizer(generators,n,p):
    """Phase-free Pauli labels (x|z), n qudits, prime p. No phase consistency claim."""
    field(n,p)
    G=matrix(generators,2*n,p)
    pair=next(((i,j) for i,g in enumerate(G) for j,h in enumerate(G[:i])
               if (dot(g[:n],h[n:],p)-dot(g[n:],h[:n],p))%p),None)
    r=rank(G,2*n,p)
    return dict(commuting=pair is None,noncommuting_pair=pair,rank=r,
                logical_qudits=n-r if pair is None else None)


def separate(predictions,costs,limit=65536):
    """Rows=fixed hypotheses; columns=deterministic experiments. Exact pair cover."""
    P=tuple(tuple(r) for r in predictions); m=len(costs)
    if any(len(r)!=m for r in P) or any(type(c) is not int or c<0 for c in costs): raise ValueError("prediction/cost shape")
    pairs=tuple(combinations(range(len(P)),2))
    masks=tuple(frozenset((i,j) for i,j in pairs if P[i][k]!=P[j][k]) for k in range(m))
    missing=set(pairs)-set().union(*masks)
    if missing: return dict(chosen=None,cost=None,indistinguishable=tuple(sorted(missing)))
    if 2**m>limit: raise BudgetExceeded("experiment subset limit")
    best=None
    for size in range(m+1):
        for J in combinations(range(m),size):
            if len(set().union(*(masks[j] for j in J)))==len(pairs):
                key=(sum(costs[j] for j in J),len(J),J)
                if best is None or key<best: best=key
    return dict(chosen=best[2],cost=best[0],indistinguishable=())
