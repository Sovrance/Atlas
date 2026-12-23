"""Named SCM and published Tiger fixture; sample generation is development-only."""
from fractions import Fraction as F
from itertools import product
from dataclasses import replace
from functools import lru_cache
import json,random
from intervention import *

def actuators(price=F(3,20),feedback=F(1),same=False):
    # X=Z=U initially, Y=X in model X or Y=Z in model Z.
    states=tuple(product(range(2),repeat=2))
    obs=("0","1","none")
    actions=(Action("inspect","observe",1),Action("set_x","intervene",1),Action("set_z","intervene",1))
    models=[]
    for h in (0,0 if same else 1):
        kernels=[]
        for a in actions:
            rows=[]
            for x,z in states:
                nx,nz=(1,z) if a.name=="set_x" else (x,1) if a.name=="set_z" else (x,z)
                j=states.index((nx,nz)); y=(nx,nz)[h]
                r=-F(1,40) if a.name=="inspect" else -price
                acc=F(1) if a.name=="inspect" else feedback
                if acc is None: row=((j,"none",F(1),r),)
                else: row=((j,str(y),acc,r),(j,str(1-y),1-acc,r))
                rows.append(row)
            kernels.append(tuple(rows))
        models.append(Model("M"+str(len(models)),(F(1,2),0,0,F(1,2)),tuple(F(w[h]) for w in states),tuple(kernels)))
    return Problem(states,obs,actions,tuple(models),2)

def tiger():
    # Reconstructed parameters: https://www.pomdp.org/examples/tiger.95.POMDP
    acts=(Action("listen","observe",1),Action("open_left","intervene",1),Action("open_right","intervene",1))
    kernels=[]
    for a in acts:
        rows=[]
        for i in (0,1):
            if a.name=="listen":
                rows.append(tuple((i,str(o),F(17,20) if o==i else F(3,20),F(-1)) for o in (0,1)))
            else:
                opened=0 if a.name=="open_left" else 1
                rows.append(tuple((j,str(o),F(1,4),F(-100) if opened==i else F(10)) for j,o in product(range(2),repeat=2)))
        kernels.append(tuple(rows))
    return Problem(("left","right"),("0","1"),acts,(Model("published",(F(1,2),F(1,2)),(0,0),tuple(kernels)),),8,F(19,20),False)

@lru_cache(None)
def tiger_bellman(p,h):
    """Independent scalar formula using published numbers, not generic kernel."""
    if h==0:return F(0)
    d=F(19,20); a=F(17,20); m=p*a+(1-p)*(1-a)
    listen=-1+d*(m*tiger_bellman(p*a/m,h-1)+(1-m)*tiger_bellman(p*(1-a)/(1-m),h-1))
    reset=d*tiger_bellman(F(1,2),h-1)
    return max(listen,10-110*p+reset,110*p-100+reset)

def checked(p,h,mode="robust",allowed=None):
    a=solve(p,h,mode,allowed=allowed); b=solve(p,h,mode,prune=False,allowed=allowed)
    assert a["score"]==b["score"]
    assert a["values"]==evaluate(p,a["policy"],h)
    return a

def jsonify(obj):
    if isinstance(obj,F):return str(obj)
    if isinstance(obj,dict):return {str(k):jsonify(v) for k,v in obj.items()}
    if isinstance(obj,(tuple,list)):return [jsonify(x) for x in obj]
    return obj

def run():
    p=actuators(); result={}
    for label,x in (("causal_alias",p),("blind",actuators(feedback=None)),("same_model",actuators(same=True)),("costly",actuators(price=F(3,5)))):
        v=checked(x,2); one=checked(x,1); passive=checked(x,2,allowed={"inspect"})
        nom=checked(x,1,"nominal")
        result[label]={"robust_two":v,"robust_one":one["score"],"passive_only":passive["score"],
                       "nominal_one":nom["score"],"nominal_one_worst":min(nom["values"]),
                       "passive_tv":tv(*readout(x,("inspect","inspect"))),"intervention_tv":tv(*readout(x,("set_x",)))}
    ext=[]
    for h in range(1,7):
        t=tiger(); a=solve(t,h); b=tiger_bellman(F(1,2),h)
        assert a["score"]==b==evaluate(t,a["policy"],h)[0]
        if h<=3:assert solve(t,h,prune=False)["score"]==b
        ext.append({"horizon":h,"value":b,"first_action":a["policy"][1],"oracle_match":True})
    rng=random.Random(2203); count=0; diff=F(0); strict=0
    for _ in range(32):
        x=actuators(F(rng.randint(1,8),20),F(rng.randint(6,10),10))
        a=checked(x,2); b=checked(x,1); diff+=a["score"]-b["score"]
        strict+=a["score"]>b["score"]; count+=1
    return jsonify({"scope":"exact development; externally defined Tiger model, local scalar oracle; no empirical calibration",
            "seed":2203,"fixtures":result,"tiger":ext,"noise_cases":{"count":count,"oracle_matches":count,
             "strict_two_over_one":strict,"mean_gain":diff/count}})
if __name__=="__main__": print(json.dumps(run(),indent=2,sort_keys=True))
