"""CSA-05b development only; parameters in protocol.md. No target inputs to build."""
import json
from math import ceil, log, pi, sqrt, exp
import numpy as np
from scipy.integrate import quad_vec
from scipy.special import digamma, roots_legendre
from scipy.linalg import eigh
import dirichlet_ritz as base

REF={11:[2.477243711229234,6.800708408386518,8.971284368499384],13:[3.1193414790086034,7.231590739418762,8.625426635032592],17:[3.728142085042045,5.635590758209155,7.282832859534252]}

def tail_bound(limit,S,c,fmax):
    # All-integer envelope for both Fourier signs. Beyond limit the
    # envelope decreases; integral after u=log n has log derivative <= -r.
    u=log(limit); B=c+S*S*(u+fmax)
    r=S*S*(u-fmax)-.5-1/u-S*S/B
    if r<=0 or u<=fmax: return float('inf')
    return 2*sqrt(2*pi)*S/(2*pi)*u*exp(u/2-.5*S*S*(u-fmax)**2)*max(1,B)/r

def build(q,c,S,method,prime_free=False):
    K=ceil(4+4*S*log(q*(1+c))/(2*pi)); f=.35*np.arange(K)
    a=int(q%4==3); ch=np.array([0]+[1 if pow(n,(q-1)//2,q)==1 else -1 for n in range(1,q)])
    limit=20000 if method=='adaptive' else 40000
    n,u,v=base.primepowers(limit)
    v=v*ch[n%q]*(not prime_free)
    def integrand(t):
        h=(log(q/pi)+np.real(digamma((.5+a+1j*t)/2)))/(2*pi)
        z=h*np.exp(-.5*((t-c)/S)**2)*np.exp(1j*f*t)
        return np.concatenate((z,t*z))
    if method=='adaptive':
        z,err=quad_vec(integrand,c-15*S,c+15*S,epsabs=1e-12,epsrel=1e-12)
    else:
        x,w=roots_legendre(64); z=np.zeros(2*K,dtype=complex)
        edges=np.linspace(c-15*S,c+15*S,ceil(30*S/2)+1)
        for l,r in zip(edges[:-1],edges[1:]):
            z+=sum(wi*integrand((r+l)/2+xi*(r-l)/2)*(r-l)/2 for xi,wi in zip(x,w))
    g,m=z[:K].copy(),z[K:].copy()
    for k,fk in enumerate(f):
        for sign in (-1,1):
            b=sign*u-fk; h=sqrt(2*pi)*S*np.exp(-.5*S*S*b*b-1j*c*b)
            g[k]-=np.sum(v*h)/(2*pi); m[k]-=np.sum(v*(c-1j*S*S*b)*h)/(2*pi)
    def toe(z):
        if abs(z[0].imag)>1e-10: raise ValueError('nonreal diagonal')
        z[0]=z[0].real
        return np.array([[z[j-i] if j>=i else z[i-j].conjugate() for j in range(K)] for i in range(K)])
    return toe(g),toe(m),tail_bound(limit,S,c,f[-1])

def solve(G,M,tail,c):
    e,V=eigh(G); floor=1e-10*max(1,abs(e).max()); keep=e>floor
    r={'K':len(e),'min_gram':float(e[0]),'rank':int(sum(keep)),'tail_bound':tail}
    if e[0]<-floor or not any(keep):return dict(r,status='REFUSE_GRAM',selected=[])
    Q=V[:,keep]/np.sqrt(e[keep]); A=Q.conj().T@M@Q; z,Y=eigh((A+A.conj().T)/2); X=Q@Y
    res=max(np.linalg.norm(M@x-t*G@x)/max(1e-300,(np.linalg.norm(M,2)+abs(t)*np.linalg.norm(G,2))*np.linalg.norm(x)) for t,x in zip(z,X.T))
    selected=[float(t) for t in z if c-2.5<t<=c+2.5]
    return dict(r,status='NUMERICAL_GATE_PASS' if res<=1e-6 and tail<=1e-8 else 'REFUSE_RESIDUAL_OR_TAIL',condition=float(e[keep][-1]/e[keep][0]),residual=float(res),selected=selected,ritz=z.tolist())

def main():
    out={}
    for q in (11,13,17):
        widths={}
        for S in (2.5,3.5):
            routes={}
            for method in ('adaptive','legendre','prime_free'):
                cells=[solve(*build(q,c,S,'adaptive' if method=='prime_free' else method,method=='prime_free'),c) for c in (2.5,7.5)]
                vals=sorted(t for cell in cells for t in cell['selected']); err=None if len(vals)!=3 else float(max(abs(np.array(vals)-REF[q])))
                routes[method]={'cells':cells,'selected':vals,'count':len(vals),'max_error':err,'pass':err is not None and err<=.005 and all(c['status']=='NUMERICAL_GATE_PASS' for c in cells)}
            A,B=routes['adaptive']['selected'],routes['legendre']['selected']; delta=None if len(A)!=len(B) else max((abs(a-b) for a,b in zip(A,B)),default=0.)
            widths[str(S)]={'routes':routes,'route_delta':delta,'pass':routes['adaptive']['pass'] and routes['legendre']['pass'] and delta is not None and delta<=.005}
        out[q]={'widths':widths,'pass':all(w['pass'] for w in widths.values())}
    print(json.dumps({'scope':'development not confirmation; no interval certification','results':out},indent=2,allow_nan=False))
if __name__=='__main__': main()
