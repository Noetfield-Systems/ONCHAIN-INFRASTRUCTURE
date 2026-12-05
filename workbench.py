"""Evidence analysis, not a production service."""
import json,sys
from pathlib import Path
def evaluate(d):
    invoices={}; events={}; totals={}; pending={}
    for o in d["invoices"]:
        k=o["id"]; n=o["amount"]
        if k in invoices or not k or type(n) is not int or n<=0: raise ValueError("invalid invoice")
        invoices[k]=o; totals[k]=0; pending[k]=0
    orphan=[]; duplicates=0; mismatches=[]
    for e in d["events"]:
        key=(e["chain"],e["tx"],e["log_index"])
        if type(e["amount"]) is not int or e["amount"]<=0 or type(e["log_index"]) is not int or e["log_index"]<0 or e["state"] not in ("finalized","pending","orphaned"): raise ValueError("invalid event")
        if key in events:
            if events[key]!=e: raise ValueError("conflicting event observations")
            duplicates+=1; continue
        events[key]=e; k=e["invoice"]; o=invoices.get(k)
        if o is None or any(o[f]!=e[f] for f in ("chain","asset","recipient")): mismatches.append(list(key)); continue
        if e["state"]=="orphaned": orphan.append(list(key))
        elif e["state"]=="pending": pending[k]+=e["amount"]
        else: totals[k]+=e["amount"]
    rows=[]
    for k,o in invoices.items():
        a=totals[k]; due=o["amount"]
        status="exact_candidate" if a==due else "overpaid" if a>due else "partial" if a else "unpaid_or_pending"
        rows.append({"invoice":k,"candidate_amount":a,"pending_amount":pending[k],"status":status})
    return {"invoices":rows,"duplicate_deliveries":duplicates,"mismatches":mismatches,"orphaned":orphan,"settlement_verified":False}

if __name__=="__main__":
    print(json.dumps(evaluate(json.loads(Path(sys.argv[1]).read_text())),indent=2,sort_keys=True))
