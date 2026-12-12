"""Exploratory finite CCM spectral triple reproduction; numerical, not a proof.
Source: arXiv:2511.22755v1, sections 2, 3 and 5.
Requires mpmath==1.3.0. Run from any directory; prints JSON.
"""
import json
import mpmath as mp

def build(x, N, include_primes=True):
    L = mp.log(x)
    j = list(range(-N, N+1))
    pp = []
    if include_primes:
        for p in range(2,x+1):
            if any(p%d==0 for d in range(2,int(p**.5)+1)):
                continue
            k=p
            while k<=x:
                pp.append((mp.log(k),mp.log(p)/mp.sqrt(k)))
                k*=p
    a,b={},{}
    for n in range(N+1):
        f=2*mp.pi*n/L
        qa=lambda y: 2*(1-y/L)*mp.cos(f*y)
        qb=lambda y: -mp.sin(f*y)/mp.pi
        # Stable expression for exp(y/2)*qa(y)-2.
        da=lambda y: 2*(mp.expm1(y/2)*(1-y/L)*mp.cos(f*y)-y/L*mp.cos(f*y)-2*mp.sin(f*y/2)**2)
        a[n]=(mp.quad(lambda y: 2*mp.cosh(y/2)*qa(y)-da(y)/(2*mp.sinh(y)),[0,L/2,L])
              -mp.log(4*mp.pi)-mp.euler-mp.log(mp.tanh(L/2))
              -sum(v*qa(y) for y,v in pp))
        b[n]=(mp.quad(lambda y: (2*mp.cosh(y/2)-mp.exp(y/2)/(2*mp.sinh(y)))*qb(y),[0,L/2,L])
              -sum(v*qb(y) for y,v in pp)) if n else mp.mpf(0)
        a[-n]=a[n]; b[-n]=-b[n]
    Q=mp.matrix([[a[i] if i==k else (b[i]-b[k])/(i-k) for k in j] for i in j])
    D=mp.diag([2*mp.pi*i/L for i in j])
    return Q,D

def solve(x,N,dps,include_primes=True):
    with mp.workdps(dps):
        Q,D=build(x,N,include_primes)
        e,V=mp.eigsy(Q)
        xi=V[:,0]
        gap=e[1]-e[0]
        parity=mp.norm(xi-mp.matrix(list(xi)[::-1]))
        norm=sum(xi)
        r={"x":x,"N":N,"dps":dps,"include_primes":include_primes,
           "gap":mp.nstr(gap,12),"parity_residual":mp.nstr(parity,8),
           "boundary_overlap":mp.nstr(abs(norm),8)}
        tol=mp.mpf("1e-12")
        floor=mp.power(10,-dps+10)*max(1,mp.norm(Q))
        if gap<=floor or parity>tol or abs(norm)<=mp.power(10,-dps+10):
            return dict(r,status="REFUSE_GROUND_STATE_GATE")
        eta=mp.matrix([1]*len(xi))
        A=D-(D*xi)*eta.T/norm
        U=V[:,1:]
        g=[e[i]-e[0] for i in range(1,len(e))]
        B=U.T*A*U
        C=mp.matrix([[mp.sqrt(g[i]/g[k])*B[i,k] for k in range(2*N)] for i in range(2*N)])
        asym=mp.norm(C-C.T)/max(1,mp.norm(C))
        r["metric_symmetry_residual"]=mp.nstr(asym,8)
        if asym>tol:
            return dict(r,status="REFUSE_METRIC_GATE")
        # Symmetrize only after residual gate; no interval enclosure claimed.
        spec=mp.eigsy((C+C.T)/2,eigvals_only=True)
        tail=2*mp.pi*(N+1)/mp.log(x)
        # Include no untouched tail modes in comparison; all compared levels
        # must lie strictly below its first positive frequency.
        pos=[v for v in spec if 0<v<tail]
        r["first_tail_frequency"]=mp.nstr(tail,15)
        r["positive_below_tail"]=[mp.nstr(v,30) for v in pos]
        return dict(r,status="NUMERICAL_ONLY")

def main():
    cases=[(3,8),(9,8),(13,12)]
    runs=[]
    # Compute spectra before evaluating targets; not a blinded experiment.
    for x,N in cases:
        low=solve(x,N,40)
        high=solve(x,N,60)
        null=solve(x,N,60,False)
        runs.append((low,high,null))
    with mp.workdps(60):
        targets=[mp.im(mp.zetazero(i)) for i in range(1,4)]
        report=[]
        for low,high,null in runs:
            if any(r["status"]!="NUMERICAL_ONLY" or len(r["positive_below_tail"])<3 for r in (low,high)):
                raise RuntimeError("insufficient valid levels")
            a=[mp.mpf(v) for v in low["positive_below_tail"][:3]]
            b=[mp.mpf(v) for v in high["positive_below_tail"][:3]]
            delta=max(abs(v-w) for v,w in zip(a,b))
            error=max(abs(v-w) for v,w in zip(b,targets))
            if delta>mp.mpf("1e-10") or null["status"]!="REFUSE_GROUND_STATE_GATE":
                raise RuntimeError("pilot control/precision failure")
            report.append(dict(low=low,high=high,prime_free_control=null,
                               max_precision_delta=mp.nstr(delta,12),
                               max_first3_error=mp.nstr(error,12)))
        print(json.dumps(dict(scope="exploratory reproduction, not interval-certified",
            targets=[mp.nstr(v,30) for v in targets],runs=report,
            rh_proof_claim=False,physical_bridge="UNTESTED"),indent=2))
if __name__=="__main__":
    main()
