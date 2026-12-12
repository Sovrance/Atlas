"""CSA-10: independent quadratic quantum model and local dilation trace.
Numerical reproduction only; no measured data, no physical unification claim.
"""
import json
from fractions import Fraction
from math import ceil, exp, log, pi, sqrt, sinh, cosh, gcd
import numpy as np
from scipy.special import roots_hermite


def exact_local(p, n, d, u, v):
    # Projection on normalized ball indicators, support Z_p, cell p^n Z_p.
    # For d<0 use U_w^*=U_(1/w), which has the same real trace here.
    assert gcd(u*v,p)==1
    if d<0: d,u,v=-d,v,u
    m=p**n
    count=sum((p**d*u*x-v*x)%m==0 for x in range(m))
    return Fraction(count*count,p**d)


def local_limit(p,d,u,v):
    # |w|_p/|1-w|_p^2. None means the identity.
    if d<0: return local_limit(p,-d,v,u)
    if d: return Fraction(1,p**d)
    if u==v: return None
    k=0; a=abs(u-v)
    while a%p==0: k+=1; a//=p
    return Fraction(p**(2*k))


def closed(t,beta):
    # t=log(a), beta=dimensionless oscillator inverse temperature.
    # Tr(exp(-beta H_osc) U_t), with H_osc dimensionless.
    return 1/sqrt(4*sinh(t/2)**2+4*cosh(t)*sinh(beta/2)**2)


def hermite_polys(x,N):
    rows=[np.ones_like(x)]
    if N>1: rows.append(sqrt(2)*x)
    for n in range(1,N-1):
        rows.append(sqrt(2/(n+1))*x*rows[-1]-sqrt(n/(n+1))*rows[-2])
    return np.array(rows)


def fock(t,beta,N):
    # Direct overlaps of oscillator Hermite wavefunctions with dilated ones.
    # Gauss-Hermite exactly integrates the polynomial in exact arithmetic.
    a=exp(t); x,w=roots_hermite(N+8)
    scale=sqrt(2/(1+a**-2))
    h=hermite_polys(scale*x,N); k=hermite_polys(scale*x/a,N)
    overlaps=(h*k)@w * scale/sqrt(pi*a)
    val=float(np.exp(-beta*(np.arange(N)+.5))@overlaps)
    tail=exp(-beta*(N+.5))/(-np.expm1(-beta))
    return val,float(tail)


def main():
    checks=0; identity=[]
    for p in (2,3,5,7):
        for d in (-2,-1,0,1,2):
            for u,v in ((1,1),(1+p,1),(1+p*p,1),(1,1+p)):
                for n in (1,2,3):
                    got=exact_local(p,n,d,u,v); lim=local_limit(p,d,u,v)
                    if lim is None:
                        assert got==p**(2*n); identity.append([p,n,str(got)])
                    elif d: assert got==lim
                    else: assert got==min(lim,p**(2*n))
                    checks+=1
    # Product formula: squared normalized local traces for positive rational
    # a != 1, including the real place, multiply to 1 exactly.
    products=0
    for n in range(1,13):
        for m in range(1,13):
            if gcd(n,m)!=1 or n==m: continue
            a=Fraction(n,m); value=a/(1-a)**2
            b=n*m*abs(n-m); p=2
            while p<=b:
                if b%p==0:
                    def norm(x):
                        d=0
                        while x%p==0: x//=p; d+=1
                        return d
                    va=norm(n)-norm(m); vdiff=norm(abs(n-m))-norm(m)
                    value*=Fraction(p)**(-va+2*vdiff)
                    while b%p==0: b//=p
                p+=1
            assert value==1; products+=1
    rows=[]
    for beta in (.25,.5,1.):
        for t in (-1.,-.5,0.,.5,1.):
            N=ceil(40/beta); y,tail=fock(t,beta,N); z=closed(t,beta)
            assert abs(y-z)<1e-11
            rows.append(dict(t=t,beta=beta,N=N,trace=z,fock=y,error=abs(y-z),analytic_fock_tail=tail,
                normalized=2*sinh(beta/2)*z))
    limrows=[]
    for t in (.25,.5,1.):
        target=1/(2*abs(sinh(t/2)))
        vals=[closed(t,b) for b in (.1,.01,.001)]
        assert abs(vals[-1]-target)<abs(vals[0]-target)
        limrows.append(dict(t=t,regularized=vals,limit=target,det_fixed_point=target**-2))
    # Multiplying U_t by exp(i c t) preserves the classical action but changes
    # the complex trace. This exact countermodel is described in the note.
    print(json.dumps(dict(scope='model-level reproduction; not empirical evidence',local_squared_trace_checks=checks,product_formula_checks=products,
      identity_examples=identity,thermal_cases=rows,limit_cases=limrows,
      max_fock_error=max(r['error'] for r in rows),max_analytic_tail=max(r['analytic_fock_tail'] for r in rows),
      physical_bridge='MATHEMATICAL_ANALOGUE_ONLY',rh_proof_claim=False),indent=2))

if __name__=='__main__':main()
