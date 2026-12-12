"""CSA-08: rank-one Dirichlet theta/Mellin reproduction, not a spectral realization."""
import json
from math import gcd
import mpmath as mp


def quadratic(q):
    return [0]+[1 if pow(n,(q-1)//2,q)==1 else -1 for n in range(1,q)]


def sectors():
    return [(str(q), quadratic(q)) for q in (3,5,7,11,13,17)]+[
        ('4',[0,1,0,-1]),('8',[0,1,0,-1,0,-1,0,1]),
        ('5i',[0,1,1j,-1j,-1]),('5-i',[0,1,-1j,1j,-1]),
        ('12',[quadratic(3)[n%3]*[0,1,0,-1][n%4] for n in range(12)])]


def conjugate(c):
    return [mp.conj(v) for v in c]


def parity(c):
    return int(c[-1]==-1)


def epsilon(c):
    q=len(c); a=parity(c)
    return sum(v*mp.exp(2j*mp.pi*j/q) for j,v in enumerate(c))/(mp.j**a*mp.sqrt(q))


def theta(c,t,N):
    q=len(c); a=parity(c)
    return 2*sum(c[n%q]*n**a*mp.exp(-mp.pi*n*n*t/q) for n in range(1,N+1))


def half_mellin(c,s,N):
    q=len(c); a=parity(c); b=(s+a)/2
    return sum(c[n%q]*n**a*(mp.pi*n*n/q)**(-b)*mp.gammainc(b,mp.pi*n*n/q,mp.inf)
               for n in range(1,N+1) if c[n%q])


def completed(c,s,N,root=None):
    return half_mellin(c,s,N)+(epsilon(c) if root is None else root)*half_mellin(conjugate(c),1-s,N)


def hurwitz_completed(c,s):
    q=len(c); a=parity(c)
    L=q**(-s)*sum(c[j%q]*mp.zeta(s,mp.mpf(j)/q) for j in range(1,q+1) if c[j%q])
    return (q/mp.pi)**((s+a)/2)*mp.gamma((s+a)/2)*L


def main():
    mp.mp.dps=40
    rows=[]
    for label,c in sectors():
        q=len(c); a=parity(c); e=epsilon(c)
        # Test Fourier inversion on independently summed theta series.
        err=max(abs(theta(c,t,120)-e*t**(-mp.mpf('0.5')-a)*theta(conjugate(c),1/t,120))
                for t in map(mp.mpf,('0.25','0.7','1','2','4')))
        ss=[mp.mpc('0.5','2'),mp.mpc('0.8','5'),mp.mpc('1.7','1')]
        # Independent Hurwitz-zeta route, not the functional equation by construction.
        rel=max(abs(completed(c,s,32)-hurwitz_completed(c,s))/max(mp.mpf('1e-30'),abs(hurwitz_completed(c,s))) for s in ss)
        tail_delta=max(abs(completed(c,s,24)-completed(c,s,32)) for s in ss)
        wrong=max(abs(completed(c,s,32,root=-e)-hurwitz_completed(c,s)) for s in ss)
        assert abs(abs(e)-1)<mp.mpf('1e-35') and err<mp.mpf('1e-34') and rel<mp.mpf('1e-30')
        assert wrong>mp.mpf('1e-5')
        rows.append({'sector':label,'q':q,'parity':a,'epsilon':[float(mp.re(e)),float(mp.im(e))],
                     'theta_abs_error':float(err),'mellin_relative_error':float(rel),
                     'N24_vs_N32_abs':float(tail_delta),'wrong_root_abs_error':float(wrong)})
    print(json.dumps({'scope':'numerical theta/Mellin reproduction; not interval certified', 'dps':40,'rows':rows,'physical_bridge':'UNTESTED'},indent=2))


if __name__=='__main__': main()
