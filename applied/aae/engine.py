"""AAE reference pilot: exact prime-field, small-instance algorithms."""
from itertools import product, combinations
from math import isqrt

def field(n,p):
    if type(n) is not int or n<0: raise ValueError("nonnegative integer dimension required")
    if type(p) is not int or p<2 or any(p%d==0 for d in range(2,isqrt(p)+1)): raise ValueError("prime required")

def matrix(rows,n,p):
    field(n,p)
    a=[]
    for r in rows:
        r=tuple(r)
        if len(r)!=n or any(type(x) is not int for x in r): raise ValueError("integer row of specified width required")
        a.append(tuple(x%p for x in r))
    return tuple(a)

def rref(rows,n,p):
    a=[list(r) for r in matrix(rows,n,p)]
    piv=[]
    for j in range(n):
        k=next((k for k in range(len(piv),len(a)) if a[k][j]),None)
        if k is None: continue
        i=len(piv); a[i],a[k]=a[k],a[i]
        a[i]=[x*pow(a[i][j],-1,p)%p for x in a[i]]
        for k in range(len(a)):
            if k!=i:
                t=a[k][j]; a[k]=[(x-t*y)%p for x,y in zip(a[k],a[i])]
        piv.append(j)
    return tuple(map(tuple,a[:len(piv)])),tuple(piv)

def kernel(rows,n,p):
    a,piv=rref(rows,n,p)
    out=[]
    for j in range(n):
        if j in piv: continue
        v=[0]*n; v[j]=1
        for i,k in enumerate(piv): v[k]=-a[i][j]%p
        out.append(tuple(v))
    return tuple(out)

def analyze(C,n,p):
    k=kernel(C,n,p)
    return dict(rank=n-len(k),basis=k,sectors=p**(n-len(k)),fiber=p**len(k))

def architectures(n,p):
    field(n,p)
    for m in range(n+1):
        for piv in combinations(range(n),m):
            slots=[(i,j) for i,k in enumerate(piv) for j in range(k+1,n) if j not in piv]
            for vals in product(range(p),repeat=len(slots)):
                a=[[0]*n for _ in piv]
                for i,j in enumerate(piv): a[i][j]=1
                for (i,j),v in zip(slots,vals): a[i][j]=v
                yield tuple(map(tuple,a))

def vectors(b,n,p):
    b=matrix(b,n,p)
    for c in product(range(p),repeat=len(b)):
        yield tuple(sum(t*v[j] for t,v in zip(c,b))%p for j in range(n))

def compile_change(C,n,p,i,delta):
    field(n,p)
    if type(i) is not int or type(delta) is not int or not 0<=i<n or delta%p==0: raise ValueError("nonzero requested change required")
    return min((v for v in vectors(kernel(C,n,p),n,p) if v[i]==delta%p),
               key=lambda v:(sum(x!=0 for x in v),v),default=None)

def blind(C,P,n,p):
    return kernel([*C,*P],n,p)

def sensors(C,P,candidates,n,p):
    """Candidates are (nonnegative cost, scalar row); return indices or None."""
    b=blind(C,P,n,p); d=len(b); chosen=[]; rows=[]
    candidates=tuple((cost,matrix([row],n,p)[0]) for cost,row in candidates)
    if any(type(cost) is not int or cost<0 for cost,row in candidates): raise ValueError("nonnegative integer sensor cost required")
    for i in sorted(range(len(candidates)),key=lambda i:(candidates[i][0],i)):
        if len(rows)==d: break
        row=candidates[i][1]
        r=tuple(sum(x*y for x,y in zip(row,v))%p for v in b)
        if len(rref([*rows,r],d,p)[1])>len(rows):
            rows.append(r); chosen.append(i)
    return tuple(chosen) if len(rows)==d else None
