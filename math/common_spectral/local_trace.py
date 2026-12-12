"""CSA-09 exact finite local trace and ramified Fourier checks; not a global trace formula."""
from functools import lru_cache
from math import gcd, lcm
import json


def trim(p):
    while p and not p[-1]: p.pop()
    return p


def divide(p,d):
    p=trim(list(p)); q=[0]*max(0,len(p)-len(d)+1)
    while len(p)>=len(d):
        j=len(p)-len(d); c=p[-1]; q[j]=c
        for i,v in enumerate(d): p[j+i]-=c*v
        trim(p)
    return trim(q),p


@lru_cache(None)
def cyclo(n):
    p=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0:
            p,r=divide(p,cyclo(d)); assert not r
    return tuple(p)


def red(terms,L):
    p=[0]*L
    for e,c in terms: p[e%L]+=c
    return divide(p,cyclo(L))[1]


def vp(n,p):
    assert n
    k=0
    while n%p==0: n//=p; k+=1
    return k


def fixed(m,w): return sum((w*x-x)%m==0 for x in range(m))


def quadratic(p): return [None]+[0 if pow(x,(p-1)//2,p)==1 else 1 for x in range(1,p)]


def main():
    trace=stable=crt=0
    for p in (2,3,5,7):
        for k in (1,2,3):
            m=p**k
            for w in range(1,17):
                if gcd(w,p)!=1: continue
                n=fixed(m,w); assert n==gcd(w-1,m); trace+=1
                if w!=1 and k>vp(w-1,p):
                    assert n==p**vp(w-1,p); stable+=1
    for a,b in ((4,9),(8,5),(9,25),(7,8)):
        for w in range(1,17):
            if gcd(w,a*b)!=1:continue
            assert fixed(a*b,w)==fixed(a,w)*fixed(b,w); crt+=1
    # Spherical finite additive Fourier identity for subgroup p^j Z/p^k Z.
    spherical=0
    for p in (2,3,5):
        for k in (1,2,3):
            m=p**k
            for j in range(k+1):
                for y in range(m):
                    lhs=red(((x*y,1) for x in range(0,m,p**j)),m)
                    rhs=[p**(k-j)] if y%p**(k-j)==0 else []
                    assert lhs==rhs; spherical+=1
    # Character exponents (None=nonunit). Primitive mod 3,4,5,7,8,9.
    c9=[None]*9
    for j in range(6):c9[pow(2,j,9)]=j%3
    cases=[(3,1,2,quadratic(3)),(2,2,2,[None,0,None,1]),
           (5,1,2,quadratic(5)),(7,1,2,quadratic(7)),
           (2,3,2,[None,0,None,1,None,1,None,0]),(3,2,3,c9)]
    ramified=orth=projector=0
    for p,c,r,ch in cases:
        q=p**c; units=[x for x in range(q) if ch[x] is not None]
        assert red(((ch[x],1) for x in units),r)==[]; orth+=1
        for k in (c,c+1):
            m=p**k; L=lcm(m,r); step=m//q
            tau=[(-ch[x]*(L//r)+x*(L//q),1) for x in units]
            um=[x for x in range(m) if gcd(x,p)==1]
            for y in range(m):
                lhs=red(((-ch[x%q]*(L//r)+x*y*(L//m),1) for x in um),L)
                rhs=[] if y%step or ch[(y//step)%q] is None else red(((e+ch[(y//step)%q]*(L//r),v*step) for e,v in tau),L)
                assert lhs==rhs; ramified+=1
            # Trace of the character projector times scaling S_w, multiplied
            # by |units|. S_w e_x=e_(wx). Rank = k-c+1 valuation orbits.
            for w in range(1,min(m,12)):
                if gcd(w,p)!=1:continue
                lhs=red(((-ch[u%q],fixed(m,u*w)) for u in um),r)
                rhs=red(((ch[w%q],len(um)*(k-c+1)),),r)
                assert lhs==rhs; projector+=1
    # Controls: identity fixed count grows; nonunit is not invertible;
    # constant ramified test is orthogonal to nontrivial character, adapted test integrates to one.
    assert [fixed(3**k,1) for k in (1,2,3)]==[3,9,27]
    assert len({2*x%8 for x in range(8)})==4
    result={'scope':'exact finite identities; unit scalings only; no global adelic trace or spectral operator',
        'local_fixed_point_checks':trace,'stabilized_trace_checks':stable,'crt_trace_checks':crt,
        'spherical_fourier_checks':spherical,'ramified_fourier_checks':ramified,
        'ramified_unit_orthogonality_checks':orth,'character_projector_trace_checks':projector,
        'identity_divergence_control':[3,9,27],'nonunit_image_size_control':4,
        'zero_targets_used':0,'physical_bridge':'UNTESTED','rh_proof_claim':False}
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
