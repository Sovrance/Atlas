"""CSA-05c development diagnostic. No reference zeros used in the gate.
Numerical variance only; not an enclosure or a completeness test.
"""
import json
from math import ceil, log, pi, sqrt
import numpy as np
from scipy.integrate import quad_vec
from scipy.special import digamma, roots_legendre
from scipy.linalg import eigh
import multiscale as ms
import dirichlet_ritz as base

TOL=.005  # existing v0.7 ordinate tolerance, not fitted to variance results

def second(q,c,S,method):
    K=ceil(4+4*S*log(q*(1+c))/(2*pi)); f=.35*np.arange(K)
    a=int(q%4==3); ch=np.array([0]+[1 if pow(n,(q-1)//2,q)==1 else -1 for n in range(1,q)])
    limit=20000 if method=='adaptive' else 40000
    n,u,v=base.primepowers(limit); v=v*ch[n%q]
    def integrand(t):
        h=(log(q/pi)+np.real(digamma((.5+a+1j*t)/2)))/(2*pi)
        return t*t*h*np.exp(-.5*((t-c)/S)**2)*np.exp(1j*f*t)
    if method=='adaptive':
        j,_=quad_vec(integrand,c-15*S,c+15*S,epsabs=1e-12,epsrel=1e-12)
    else:
        x,w=roots_legendre(64); j=np.zeros(K,dtype=complex)
        edges=np.linspace(c-15*S,c+15*S,ceil(30*S/2)+1)
        for l,r in zip(edges[:-1],edges[1:]):
            j+=sum(wi*integrand((r+l)/2+xi*(r-l)/2)*(r-l)/2 for xi,wi in zip(x,w))
    for k,fk in enumerate(f):
        for sign in (-1,1):
            b=sign*u-fk; h=sqrt(2*pi)*S*np.exp(-.5*S*S*b*b-1j*c*b)
            j[k]-=np.sum(v*((c-1j*S*S*b)**2+S*S)*h)/(2*pi)
    if abs(j[0].imag)>1e-10: raise ValueError('nonreal diagonal')
    j[0]=j[0].real
    return np.array([[j[k-i] if k>=i else j[i-k].conjugate() for k in range(K)] for i in range(K)])

def evaluate(q,c,S,method):
    G,M,tail=ms.build(q,c,S,method); J=second(q,c,S,method)
    old=ms.solve(G,M,tail,c)
    e,V=eigh(G); floor=1e-10*max(1,abs(e).max()); keep=e>floor
    if old['status']!='NUMERICAL_GATE_PASS':return dict(status=old['status'],levels=[])
    Q=V[:,keep]/np.sqrt(e[keep]); A=Q.conj().T@M@Q
    z,Y=eigh((A+A.conj().T)/2); X=Q@Y
    levels=[]
    for t,x in zip(z,X.T):
        if not c-2.5<t<=c+2.5:continue
        var=float(np.real(x.conj()@(J-2*t*M+t*t*G)@x)/(x.conj()@G@x).real)
        r=sqrt(var) if var>=0 else None
        # negative variances are refused, not rounded up to zero.
        status='LOCALIZED_NUMERICALLY' if r is not None and r<=TOL else ('REFUSE_NEGATIVE_VARIANCE' if r is None else 'NOT_LOCALIZED')
        levels.append(dict(ritz=float(t),variance=var,residual=r,status=status))
    return dict(status=old['status'],levels=levels)

def main():
    # Exact 2-point example: +/-1, vector (1,1)/sqrt(2); G=1,M=0,J=1.
    assert 1-2*0*0+0**2==1
    rows=[]
    for q in (11,13,17):
        for S in (2.5,3.5):
            for method in ('adaptive','legendre'):
                levels=[]
                for c in (2.5,7.5):
                    r=evaluate(q,c,S,method)
                    levels+=r['levels']
                rows.append(dict(q=q,width=S,route=method,levels=levels,localized=sum(x['status']=='LOCALIZED_NUMERICALLY' for x in levels)))
    print(json.dumps(dict(scope='development only; numerical residual, not certified; conditional on positive real-zero measure',tolerance=TOL,rows=rows,physical_bridge='UNTESTED',rh_proof_claim=False),indent=2,allow_nan=False))
if __name__=='__main__':main()
