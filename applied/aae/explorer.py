"""CLI: python explorer.py example.json. Report computed results, not production actions."""
import argparse
import json
try:
    from .extended import *
except ImportError:
    from extended import *


def explore(spec):
    n,p=spec["n"],spec["p"]
    C,P=matrix(spec["constraints"],n,p),matrix(spec["observations"],n,p)
    candidates=tuple((x["cost"],x["row"]) for x in spec["candidate_sensors"])
    report={"architecture":analyze(C,n,p),"static_blind":blind(C,P,n,p),
            "sensor_plan":certificate(C,P,candidates,n,p)}
    req=spec["request"]
    try:
        v=bounded_change(C,n,p,req["coordinate"],req["delta"])
        report["change"]={"status":"INFEASIBLE" if v is None else "EXACT_OPTIMUM",
                          "vector":v,"invisible_to_current_observations":None if v is None else all(dot(r,v,p)==0 for r in P)}
    except BudgetExceeded:
        report["change"]={"status":"BUDGET_EXCEEDED"}
    try:
        report["sensor_certificate_replay"]=verify_certificate(report["sensor_plan"],C,P,candidates,n,p)
    except BudgetExceeded:
        report["sensor_certificate_replay"]="BUDGET_EXCEEDED"
    if "migration" in spec:
        S=spec["migration"]
        report["migration"]=migration(C,S["constraints"],S["transform"],S["sector_map"],n,S["destination_n"],p)
    if "dynamics" in spec:
        report["dynamics"]=dynamic(C,P,spec["dynamics"],n,p)
    return report


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("specification")
    args=parser.parse_args()
    with open(args.specification) as f:
        print(json.dumps(explore(json.load(f)),indent=2,sort_keys=True))


if __name__=="__main__":
    main()
