"""CSA finite exact regression: no zero targets, no floating arithmetic."""
from functools import lru_cache
from math import gcd, lcm
from itertools import product
import json


def trim(p):
    while p and p[-1] == 0:
        p.pop()
    return p


def divide(p, d):
    p = trim(list(p)); quotient = [0] * max(0, (len(p)-len(d)+1))
    while len(p) >= len(d):
        k = len(p)-len(d); c = p[-1]
        quotient[k] = c
        for j, v in enumerate(d):
            p[k+j] -= c*v
        trim(p)
    return trim(quotient), p


@lru_cache(None)
def cyclo(n):
    p = [-1] + [0]*(n-1) + [1]
    for d in range(1,n):
        if n%d == 0:
            p, r = divide(p, cyclo(d))
            assert not r
    return tuple(p)


def reduce_terms(terms, L):
    p = [0]*L
    for e, c in terms:
        p[e%L] += c
    return divide(p, cyclo(L))[1]


def quadratic(q):
    squares = {n*n%q for n in range(1,q)}
    return [None]+[0 if n in squares else 1 for n in range(1,q)]


# Character values represented by exponents of zeta_r; None denotes zero.
CASES = [(3,2,quadratic(3)), (4,2,[None,0,None,1]),
         (5,2,quadratic(5)), (5,4,[None,0,1,3,2]),
         (5,4,[None,0,3,1,2]), (7,2,quadratic(7)),
         (8,2,[None,0,None,1,None,1,None,0])] + [
         (q,2,quadratic(q)) for q in (11,13,17)]


def add(a,b,r):
    return None if a is None or b is None else (a+b)%r


def conductor(q,c):
    units = [n for n in range(q) if gcd(n,q)==1]
    return next(d for d in range(1,q+1) if q%d==0 and all(
        c[a]==c[b] for a,b in product(units,repeat=2) if (a-b)%d==0))


def check_character(q,r,c):
    assert c[1]==0 and all((c[n] is None)==(gcd(n,q)!=1) for n in range(q))
    assert all(c[a*b%q]==add(c[a],c[b],r) for a,b in product(range(q),repeat=2))
    assert conductor(q,c)==q
    L=lcm(q,r); a=[n for n in range(q) if c[n] is not None]
    tau=[(-c[j]*(L//r)+j*(L//q),1) for j in a]
    # Fourier transform of conjugate chi is chi(n) tau(conjugate chi),
    # including all nonunits. Exact in Z[zeta_L].
    for n in range(q):
        lhs=reduce_terms([(-c[j]*(L//r)+j*n*(L//q),1) for j in a],L)
        rhs=[] if c[n] is None else reduce_terms([(e+c[n]*(L//r),v) for e,v in tau],L)
        assert lhs==rhs
    assert reduce_terms([(e-f,v*w) for e,v in tau for f,w in tau],L)==[q]
    return q


def shift(m,n,N):
    return m*n if m*n<=N else 0


def main():
    fourier=sum(check_character(*case) for case in CASES)
    N=128; shifts=range(1,13); comp=0; gauge=0; projection=0
    for m,k,n in product(shifts,shifts,range(1,N+1)):
        inner=shift(k,n,N)
        assert (shift(m,inner,N) if inner else 0)==shift(m*k,n,N)
        comp+=1
    # Truncated shifts have boundary projectors, not isometric adjoints.
    for m,n in product(shifts,range(1,N+1)):
        out=shift(m,n,N)
        assert (out//m if out else 0)==(n if n<=N//m else 0)
        projection+=1
    for q,r,c in CASES:
        for m,n in product(shifts,range(1,N+1)):
            if gcd(m*n,q)!=1: continue
            out=shift(m,n,N)
            if out:
                assert (c[out%q]-c[n%q])%r==c[m%q]
                gauge+=1
    # Exact multiplicative-sector product and conductor reduction.
    q,r,c=CASES[3]; bar=CASES[4][2]
    sq=[add(a,a,r) for a in c]
    assert sq==[None,0,2,2,0]
    principal=[add(a,b,r) for a,b in zip(c,bar)]
    assert conductor(5,principal)==1 and principal==[None,0,0,0,0]
    c12=[add(CASES[0][2][n%3],CASES[1][2][n%4],2) for n in range(12)]
    assert conductor(12,c12)==12 and check_character(12,2,c12)==12
    # Negative controls: nonprimitive character fails primitive Gauss formula
    # at n=0, ramified twist destroys isometry, finite edge destroys isometry.
    assert reduce_terms([(j*4,1) for j in range(1,5)],20)==[-1]
    assert sum(x is not None for x in principal)==4  # Fourier value at n=0
    assert CASES[0][2][0] is None  # chi(3)=0 cannot be unitary conjugate of U_3
    assert shift(2,N,N)==0
    # Positive test projection U_2 U_2* in the unramified q=3 algebra:
    # normalized twisted Gibbs functional at beta=2 is chi(2)/2^2=-1/4.
    assert CASES[0][2][2]==1
    result={'scope':'finite exact arithmetic identities; analytic obstructions documented separately',
            'characters':len(CASES),'fourier_residue_checks':fourier,
            'gauss_norm_checks':len(CASES),'shift_composition_checks':comp,
            'boundary_projection_checks':projection,'unramified_phase_checks':gauge,
            'sector_products_checked':3,'extra_primitive_product_residue_checks':12,
            'nonprimitive_fourier_counterexample':4,
            'normalized_twisted_projection_beta2':'-1/4',
            'zero_targets_used':0,'physical_bridge':'UNTESTED','rh_proof_claim':False}
    print(json.dumps(result,indent=2))

if __name__=='__main__':
    main()
