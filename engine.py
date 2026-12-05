"""Bounded specialist reference instrument. Local explicit inputs only."""
import json
import sys
from pathlib import Path

def analyze(data):
    orders={}; seen=set(); results=[]
    for o in data["orders"]:
        if o["id"] in orders or type(o["amount"]) is not int or o["amount"]<=0 or type(o["chain"]) is not int: raise ValueError("invalid order")
        orders[o["id"]]=o
    for r in data["receipts"]:
        if type(r["amount"]) is not int or r["amount"]<=0 or type(r["chain"]) is not int or type(r["log_index"]) is not int or r["log_index"]<0 or type(r["finalized"]) is not bool: raise ValueError("invalid receipt")
        key=(r["chain"],r["tx"],r["log_index"])
        if key in seen: raise ValueError("duplicate chain event")
        seen.add(key)
        o=orders.get(r["order"])
        exact=o is not None and all(o[k]==r[k] for k in ("chain","asset","recipient","amount"))
        results.append({"order":r["order"],"event":list(key),"status":"candidate_match" if exact and r["finalized"] else "pending_or_mismatch"})
    matched={}
    for r in results:
        if r["status"]=="candidate_match": matched[r["order"]]=matched.get(r["order"],0)+1
    for r in results:
        if matched.get(r["order"],0)>1: r["status"]="ambiguous_multiple_receipts"
    return {"records":results,"independent_chain_verification":False,"payment_settled":False}

if __name__ == "__main__":
    if len(sys.argv)!=2: raise SystemExit("usage: python engine.py input.json")
    result=analyze(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    print(json.dumps(result,indent=2,sort_keys=True))
