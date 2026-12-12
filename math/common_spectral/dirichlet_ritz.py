"""CSO-02d exploratory finite spectral moment compression. No zero inputs to build."""
import json
from math import gcd, isqrt, log, pi, sqrt
import numpy as np
from scipy.special import digamma, roots_hermite
from scipy.integrate import quad_vec
from scipy.linalg import eigh

CHARS = {'3.2':[0,1,-1], '4.3':[0,1,0,-1], '5.4':[0,1,-1,-1,1],
         '5.2':[0,1,1j,-1j,-1], '5.3':[0,1,-1j,1j,-1],
         '7.6':[0,1,1,-1,1,-1,-1], '8.5':[0,1,0,-1,0,-1,0,1]}
K, CENTER, WIDTH, STEP = 8, 12., 3., .55

def validate(c):
    q=len(c); units=[i for i in range(q) if gcd(i,q)==1]
    assert c[1]==1 and c[-1] in (-1,1)
    assert all(abs(c[i])==1 if i in units else c[i]==0 for i in range(q))
    assert all(c[(i*j)%q]==c[i]*c[j] for i in range(q) for j in range(q))
    assert all(any(c[i]!=c[j] for i in units for j in units if (i-j)%d==0)
               for d in range(1,q) if q%d==0)

def primepowers(limit):
    sieve=np.ones(limit+1,dtype=bool); sieve[:2]=False
    for p in range(2,isqrt(limit)+1):
        if sieve[p]: sieve[p*p::p]=False
    terms=[]
    for p in np.flatnonzero(sieve):
        n=int(p)
        while n<=limit:
            terms.append((n,log(p))); n*=int(p)
    n=np.array([r[0] for r in terms]); u=np.log(n)
    return n,u,np.array([r[1] for r in terms])/np.sqrt(n)

def build(c, limit=10000, method='hermite', center=CENTER, control=None):
    validate(c); q=len(c); parity=int(c[-1]==-1)
    if control=='wrong_parity': parity=1-parity
    n,u,weight=primepowers(limit); chi=np.array(c)[n%q]
    if control=='prime_free': chi=chi*0
    if control=='conjugate': chi=chi.conj()
    freqs=STEP*np.arange(K); S=WIDTH
    def kernel(t):
        return (log(q/pi)+np.real(digamma((.5+parity+1j*t)/2)))/(2*pi)
    if method=='hermite':
        z,w=roots_hermite(160); t=center+sqrt(2)*S*z
        smooth=kernel(t)*w*sqrt(2)*S
        ph=np.exp(1j*t[:,None]*freqs[None,:])
        g=smooth@ph; m=(smooth*t)@ph
    elif method=='adaptive':
        def integrand(t):
            f=kernel(t)*np.exp(-.5*((t-center)/S)**2)*np.exp(1j*freqs*t)
            return np.concatenate((f,t*f))
        v,_=quad_vec(integrand,center-15*S,center+15*S,epsabs=1e-12,epsrel=1e-12)
        g,m=v[:K],v[K:]
    else: raise ValueError(method)
    for k,f in enumerate(freqs):
        def trans(v):
            b=v-f
            h=sqrt(2*pi)*S*np.exp(-.5*S*S*b*b-1j*center*b)
            return h,(center-1j*S*S*b)*h
        h,th=trans(u); hm,thm=trans(-u)
        g[k]-=np.sum(weight*(chi*h+chi.conj()*hm))/(2*pi)
        m[k]-=np.sum(weight*(chi*th+chi.conj()*thm))/(2*pi)
    if max(abs(g[0].imag),abs(m[0].imag))>1e-10: raise RuntimeError('nonreal diagonal')
    g[0]=g[0].real; m[0]=m[0].real
    def toe(x):return np.array([[x[j-i] if j>=i else x[i-j].conjugate() for j in range(K)] for i in range(K)])
    return toe(g),toe(m)

def solve(G,M):
    ev=np.linalg.eigvalsh(G)
    result={'min_gram':float(ev[0]),'condition':None,'ritz':None}
    if ev[0]<=1e-10:return result
    result['condition']=float(ev[-1]/ev[0]); result['ritz']=eigh(M,G,eigvals_only=True).tolist()
    return result

def main():
    # Targets only used after construction. Not a blinded experiment.
    results={}
    for label,c in CHARS.items():
        G,M=build(c); A,B=build(c,20000,'adaptive')
        r=solve(G,M); s=solve(A,B)
        r['adaptive_ritz']=s['ritz']; r['matrix_delta']=float(max(np.max(abs(G-A)),np.max(abs(M-B))))
        r['ritz_delta']=None if r['ritz'] is None or s['ritz'] is None else float(np.max(abs(np.array(r['ritz'])-s['ritz'])))
        r['controls']={}
        for control in ['prime_free','wrong_parity']:
            r['controls'][control]=solve(*build(c,control=control))
        if label=='5.2':
            r['controls']['conjugate']=solve(*build(c,control='conjugate'))
            r['conjugate_reflected_ritz']=solve(*build(CHARS['5.3'],center=-CENTER))['ritz']
        results[label]=r
    refs={'3.2':[8.039737155681467,11.249206207772935,15.704619176721626],
          '4.3':[6.020948904697597,10.243770304166555,12.988098012312423],
          '5.4':[6.648453344727715,9.83144443288667,11.958845626083515],
          '5.2':[6.183578195450854,8.45722917442323,12.674946417011356],
          '5.3':[4.132903705212852,9.44293112972851,11.2828964415816],
          '7.6':[4.475738283728683,6.845491712491377,11.16018454311953],
          '8.5':[4.899973997007037,7.628428841769398,10.806588163861712]}
    for label,r in results.items():
        target=np.array(refs[label]); r['reference_first3']=target.tolist()
        for key in ['ritz','adaptive_ritz']:
            pos=[] if r[key] is None else [x for x in r[key] if x>0][:3]
            r[key+'_max_first3_error']=None if len(pos)<3 else float(max(abs(np.array(pos)-target)))
    print(json.dumps({'scope':'exploratory finite Ritz compression conditional on real-zero interpretation; not certified','parameters':{'K':K,'center':CENTER,'width':WIDTH,'step':STEP,'limit':10000,'adaptive_limit':20000},'numpy':np.__version__,'results':results,'rh_proof_claim':False,'physical_bridge':'UNTESTED'},indent=2))
if __name__=='__main__':main()
