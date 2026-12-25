"""Independent baseline replay, fixed seed. Run python validate_extended.py."""
import json, platform, statistics
from time import perf_counter
from random import Random
import numpy as np
import sympy, scipy
from sympy import GF
from sympy.polys.matrices import DomainMatrix
from scipy.optimize import milp, Bounds, LinearConstraint
from extended import *

rng=Random(20261225)
counts={}
timings={}
def check(label,ok):
    if not ok: raise AssertionError(label)
    counts[label]=counts.get(label,0)+1

def timed(label,fn):
    t=perf_counter()
    result=fn()
    timings.setdefault(label,[]).append(perf_counter()-t)
    return result

def sym_rank(M,n,p):
    return DomainMatrix.from_list([list(r) for r in M],GF(p)).rank() if M else 0

def arank(M,n,p):
    return rank(M,n,p)

def vanish(M,v,p):
    return all(sum(a*b for a,b in zip(r,v))%p==0 for r in M)

def brute(M,n,p):
    return {v for v in product(range(p),repeat=n) if vanish(M,v,p)}

def step(A,x,p):
    return tuple(sum(a*b for a,b in zip(r,x))%p for r in A)

def binary_milp(C,n):
    # x is binary, z integer; Cx - 2z = 0; requested x0=1.
    k=len(C)
    lhs=np.zeros((k+1,n+k))
    if k: lhs[:k,:n]=C; lhs[:k,n:]=-2*np.eye(k)
    lhs[k,0]=1
    rhs=np.r_[np.zeros(k),1]
    res=milp(np.r_[np.ones(n),np.zeros(k)],integrality=np.ones(n+k),
             bounds=Bounds(np.zeros(n+k),np.r_[np.ones(n),np.full(k,n)]),
             constraints=LinearConstraint(lhs,rhs,rhs),options={"mip_rel_gap":0})
    if res.status==2: return None
    if res.status!=0: raise RuntimeError(res.message)
    x=tuple(map(int,np.rint(res.x[:n])))
    assert x[0]==1 and vanish(C,x,2) and abs(sum(x)-res.fun)<1e-7
    return sum(x)

def random_matrix(k,n,p):
    return tuple(tuple(rng.randrange(p) for _ in range(n)) for _ in range(k))

def tests():
    for p in (2,3,5):
        for _ in range(25):
            n=4
            C,P,B=random_matrix(2,n,p),random_matrix(1,n,p),random_matrix(2,n,p)
            cr=timed("aae_rank",lambda: arank(C,n,p))
            sr=timed("sympy_rank",lambda: sym_rank(C,n,p))
            check("01_rank",cr==sr)
            D=DomainMatrix.from_list([list(r) for r in C],GF(p)).nullspace().to_list()
            independent=tuple(tuple(int(x)%p for x in row) for row in D)
            check("01_nullspace",set(vectors(kernel(C,n,p),n,p))==set(vectors(independent,n,p))==brute(C,n,p))
            chk=brute(C+P,n,p)
            check("04_blind",set(vectors(blind(C,P,n,p),n,p))==chk)
            cand=tuple((rng.randrange(6),r) for r in random_matrix(5,n,p))
            cert=timed("aae_sensor",lambda: certificate(C,P,cand,n,p))
            check("05_11_sensor_certificate",timed("exhaustive_sensor_replay",lambda:verify_certificate(cert,C,P,cand,n,p)))
            if cert["chosen"] is not None:
                bad=dict(cert,cost=cert["cost"]+1)
                check("11_tamper",not verify_certificate(bad,C,P,cand,n,p))
            a,b=set(vectors(C,n,p)),set(vectors(B,n,p))
            cmp=comparison(C,B,n,p)
            check("06_distance",p**cmp["intersection"]==len(a&b) and cmp["distance"]==sym_rank(C,n,p)+sym_rank(B,n,p)-2*cmp["intersection"])
            T=random_matrix(n,n,p); F=random_matrix(2,2,p)
            mig=migration(C,B,T,F,n,n,p)
            check("07_migration",mig["valid"]==all(step(B,step(T,x,p),p)==step(F,step(C,x,p),p) for x in product(range(p),repeat=n)))
            check("07_lost",set(vectors(mig["lost"],n,p))==brute(C+T,n,p))
            A=random_matrix(n,n,p); E=random_matrix(n,n,p)
            # No C restriction here; separately test preserving and rejecting domains.
            dyn=dynamic((),P,A,n,p)
            hidden=set()
            for x in product(range(p),repeat=n):
                y=x; visible=False
                for t in range(p**n+1):
                    if not vanish(P,y,p): visible=True; break
                    y=step(A,y,p)
                if not visible: hidden.add(x)
            check("08_dynamic",set(vectors(dyn["blind"],n,p))==hidden)
            result=discriminate(A,E,P,P,C,n,p)
            equivalent=True
            for x in brute(C,n,p):
                y=z=x; seen=set()
                while (y,z) not in seen:
                    seen.add((y,z))
                    if step(P,y,p)!=step(P,z,p):
                        equivalent=False; break
                    y,z=step(A,y,p),step(E,z,p)
                if not equivalent: break
            check("10_discriminate",result["equivalent"]==equivalent)
            if not equivalent:
                x=result["state"]; y=z=x
                for _t in range(result["time"]): y,z=step(A,y,p),step(E,z,p)
                j=result["channel"]
                check("10_witness",vanish(C,x,p) and step(P,y,p)[j]==result["left"]!=result["right"]==step(P,z,p)[j])
            rec=reconstruct(C,n,p)
            check("12_reconstruction",set(vectors(rec["checks"],n,p))==brute(C,n,p))
            G=random_matrix(3,4,p)
            stab=stabilizer(G,2,p)
            comm=all((g[0]*h[2]+g[1]*h[3]-g[2]*h[0]-g[3]*h[1])%p==0 for g in G for h in G)
            check("13_stabilizer",stab["commuting"]==comm and stab["rank"]==sym_rank(G,4,p))
            predictions=random_matrix(4,5,p); costs=tuple(rng.randrange(5) for _ in range(5))
            res=separate(predictions,costs)
            valid=[(sum(costs[j] for j in J),len(J),J) for k in range(6) for J in combinations(range(5),k)
                   if len({tuple(r[j] for j in J) for r in predictions})==len(predictions)]
            check("14_experiments",res["chosen"]==(min(valid)[2] if valid else None))
    for n in (6,10,14):
        for _ in range(10):
            C=random_matrix(n//2,n,2)
            x=timed("aae_change",lambda:bounded_change(C,n,2,0,1))
            val=timed("highs_change",lambda:binary_milp(C,n))
            check("03_milp",(None if x is None else sum(x))==val)
    # Scaling negative control: sparse check system with a large nullity.
    C=tuple(tuple(int(j==2*i or j==2*i+1) for j in range(28)) for i in range(4))
    try: bounded_change(C,28,2,0,1)
    except BudgetExceeded: check("03_large_guard",True)
    else: raise AssertionError("budget should stop exponential search")
    check("03_large_highs",binary_milp(C,28)==2)
    for p,n,expected in [(2,4,67),(3,3,28)]:

        spaces=list(architectures(n,p))
        canon={frozenset(vectors(M,n,p)) for M in spaces}
        check("02_enumeration",len(spaces)==len(canon)==expected)
        for r in range(n+1):
            got=synthesize(n,p,r,2)
            want=tuple(M for M in spaces if len(M)==r and all(not any(v) or sum(bool(a) for a in v)>=2 for v in brute(M,n,p)))
            check("09_synthesis",got==want)
    # Same-model and late-witness controls, valid and invalid migrations.
    I=((1,0),(0,1)); S=((0,1),(1,0)); C=((1,0),)
    check("10_equivalent_control",discriminate(I,I,C,C,(),2,2)["equivalent"])
    check("10_late_control",discriminate(I,S,C,C,(),2,2)["time"]==1)
    check("07_valid_control",migration(C,C,I,((1,),),2,2,2)["valid"])
    check("08_invariant_control",dynamic(C,C,I,2,2)["blind"]==((0,1),))
    check("13_commuting_control",stabilizer(((1,1,0,0),(0,0,1,1)),2,2)["logical_qudits"]==0)
    check("14_alias_control",separate(((0,1),(0,1)),(1,1))["chosen"] is None)
    impossible=certificate([],[],[],1,2)
    check("11_impossible",verify_certificate(impossible,[],[],[],1,2))
    check("11_invalid_obstruction",not verify_certificate(dict(impossible,obstruction=((2,),)),[],[],[],1,2))
    for fn,exc in [
        (lambda:rref([],2,4),ValueError),(lambda:rref([], -1,2),ValueError),
        (lambda:rref([[1.5]],1,2),ValueError),(lambda:list(architectures(2,4)),ValueError),
        (lambda:sensors([],[],[(0.5,(1,))],1,2),ValueError),
        (lambda:dynamic(C,C,S,2,2),ValueError),
        (lambda:bounded_change([],8,2,0,1,limit=2),BudgetExceeded),
        (lambda:synthesize(4,2,1,1,limit=1),BudgetExceeded),
        (lambda:separate(((0,1),(1,0)),(1,1),limit=1),BudgetExceeded),
        (lambda:verify_certificate({},[],[],[],8,2,limit=1),BudgetExceeded)]:
        try: fn()
        except exc: check("input_and_budget",True)
        else: raise AssertionError("expected rejection")

def integration():
    # synthetic paired configuration flags, parity invariant C; telemetry P sees first pair.
    n,p=6,2
    C=((1,1,0,0,0,0),(0,0,1,1,0,0),(0,0,0,0,1,1))
    P=((1,0,0,0,0,0),)
    candidates=((7,(0,0,1,0,0,0)),(3,(0,0,0,1,0,0)),(2,(0,0,0,0,1,0)),(9,(0,0,0,1,1,0)))
    x=bounded_change(C,n,p,2,1); cert=certificate(C,P,candidates,n,p)
    assert vanish(P,x,p) and verify_certificate(cert,C,P,candidates,n,p)
    assert sum(x)==binary_milp(tuple(tuple(row[i] for i in (2,1,0,3,4,5)) for row in C),n)
    I=tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
    # migration dropping final paired flags, compatible checks but lossy
    T=I[:4]; D=tuple(r[:4] for r in C[:2]); F=((1,0,0),(0,1,0))
    mig=migration(C,D,T,F,n,4,p)
    check("integration",mig["valid"] and mig["lost"]==((0,0,0,0,1,1),) and cert["cost"]==5)
    return dict(change=x,blind_dimension=len(blind(C,P,n,p)),sensor_certificate=cert,migration=mig,
                blind_after=len(blind(C,P+tuple(candidates[i][1] for i in cert["chosen"]),n,p)))

def physics():
    # one permutation U:r->r+1, three different graph generators as powers of U
    N=60
    groups={"cycle":(1,-1),"local_circulant":(1,-1,2,-2,3,-3),"crt_product":(20,-20,15,-15,12,-12)}
    out={}
    for name,S in groups.items():
        # normalized adjacency moment: closed walk count / degree^length
        out[name]={"degree":len(S),"closed_walks_per_vertex":{str(k):sum(sum(w)%N==0 for w in product(S,repeat=k)) for k in (2,3,4)}}
    check("physics_same_recurrence",len({(r%3,r%4,r%5) for r in range(N)})==N)
    check("physics_same_degree_different_spectrum",out["local_circulant"]["closed_walks_per_vertex"]["3"]!=out["crt_product"]["closed_walks_per_vertex"]["3"])
    return dict(N=N,period=N,register_costs=[60,12],state_information_bits=float(np.log2(N)),graphs=out)

if __name__=="__main__":
    tests()
    result={"seed":20261225,"versions":{"python":platform.python_version(),"sympy":sympy.__version__,"numpy":np.__version__,"scipy":scipy.__version__},
            "integration":integration(),"physics":physics(),"checks":counts,"total":sum(counts.values()),
            "timings_ms":{k:{"cases":len(v),"median":round(1000*statistics.median(v),4),"total":round(1000*sum(v),3)} for k,v in timings.items()}}
    print(json.dumps(result,indent=2,sort_keys=True))
