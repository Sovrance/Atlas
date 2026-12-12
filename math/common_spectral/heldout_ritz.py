"""CSA-05 fixed v0.5 baseline: no changes to the v0.4 builder or settings."""
import json
import numpy as np
import dirichlet_ritz as d

# Independently published first three positive ordinates; only used for scoring.
REF = {11: [2.477243711229234, 6.800708408386518, 8.971284368499384],
       13: [3.1193414790086034, 7.231590739418762, 8.625426635032592],
       17: [3.728142085042045, 5.635590758209155, 7.282832859534252]}


def quadratic(q):
    return [0]+[1 if pow(n,(q-1)//2,q)==1 else -1 for n in range(1,q)]


def score(r,ref):
    vals=[] if r['ritz'] is None else [v for v in r['ritz'] if v>0]
    # Ordered first-three comparison; missing levels are failures, no nearest matching.
    error=None if len(vals)<3 else float(max(abs(np.array(vals[:3])-ref)))
    return dict(r,max_first3_error=error,first3_pass=error is not None and error<=.005,
                positive_count=len(vals),missing_first3_slots=max(0,3-len(vals)),
                count_through_reference_third_plus_tol=int(sum(v<=ref[2]+.005 for v in vals)))


def main():
    assert (d.K,d.CENTER,d.WIDTH,d.STEP)==(8,12.,3.,.55)
    built={}
    for q in (11,13,17):
        c=quadratic(q)
        G,M=d.build(c,10000,'hermite'); A,B=d.build(c,20000,'adaptive')
        h,a=d.solve(G,M),d.solve(A,B)
        built[q]={'hermite':h,'adaptive':a,'matrix_delta':float(max(np.max(abs(G-A)),np.max(abs(M-B)))),
                  'ritz_delta':None if h['ritz'] is None or a['ritz'] is None else float(max(abs(np.array(h['ritz'])-a['ritz']))),
                  'controls':{k:d.solve(*d.build(c,control=k)) for k in ('prime_free','wrong_parity')}}
    for q,r in built.items():
        ref=np.array(REF[q]); r['reference']=REF[q]
        for k in ('hermite','adaptive'): r[k]=score(r[k],ref)
        r['controls']={k:score(v,ref) for k,v in r['controls'].items()}
    print(json.dumps({'scope':'fixed baseline stress test; not blinded or interval certified',
          'parameters':{'K':8,'center':12,'width':3,'step':.55,'limit':10000,'adaptive_limit':20000,'threshold':.005},
          'results':built,'physical_bridge':'UNTESTED'},indent=2))


if __name__=='__main__': main()
