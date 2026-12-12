"""Finite arithmetic benchmark; not a physical model or RH proof."""
from collections import Counter
import json
from pathlib import Path

def factor(n):
    out=Counter(); p=2
    while p*p<=n:
        while n%p==0:
            out[p]+=1; n//=p
        p+=1
    if n>1: out[n]+=1
    return out

def chi4(n):
    return (0,1,0,-1)[n%4]

def independent_occupations(limit):
    primes=[p for p in range(2,limit+1) if factor(p)==Counter({p:1})]
    states={1}
    for p in primes:
        old=states.copy(); power=p
        while power<=limit:
            states.update(n*power for n in old if n*power<=limit)
            power*=p
    return states

def main():
    N=256
    assert independent_occupations(N)==set(range(1,N+1))
    tested=0
    for a in range(1,65):
        for b in range(1,65):
            assert factor(a*b)==factor(a)+factor(b)
            assert chi4(a*b)==chi4(a)*chi4(b)
            tested+=1
    # Exact trace coefficients in the formal Dirichlet series, no floating logs.
    # Independent reconstruction of the Euler factors, twisted by chi modulo 4.
    coeff={1:1}
    for p in range(2,N+1):
        if factor(p)!=Counter({p:1}): continue
        old=coeff.copy(); power=p; k=1
        while power<=N:
            for n,c in old.items():
                if n*power<=N: coeff[n*power]=c*chi4(p)**k
            power*=p; k+=1
    assert all(coeff.get(n,0)==chi4(n) for n in range(1,N+1))
    # Change one prime occupation signature, and break multiplicativity on purpose.
    bad=factor(12); bad[2]+=1
    assert bad!=factor(3)+factor(4)
    badchi=lambda n: -chi4(n) if n==9 else chi4(n)
    assert badchi(9)!=badchi(3)**2
    result={'scope':'finite exact formal arithmetic benchmark; known identities',
            'evidence':'E0 finite integer checks only', 'N':N,
            'occupation_states':N,'composition_and_character_pairs':tested,
            'twisted_coefficients':N,'negative_controls_rejected':2,
            'physical_bridge':'UNTESTED','rh_proof_claim':False,
            'common_object_identified':False}
    print(json.dumps(result,indent=2))
    Path(__file__).with_name('certificate.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__': main()
