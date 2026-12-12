"""Adapter for Askianakis's published operation inventory; no external data vendored.
Usage: python3 math/multi_projection/audit_external_inventory.py /path/to/pinned/checkout
Checks the two Git blob IDs before parsing. Reaggregates the frozen 58-row selection.
Does not replay the Lean proof or independently adjudicate historical comparisons.
"""
import csv, hashlib, json, sys
from collections import Counter
from pathlib import Path

FILES = {
    "data/operations.csv": "2fd31220677ab98acdf69e5c43843e3b108bcbcd",
    "reconstruction-v2/rh-methods.csv": "4d9655767310d74f7ba1f32614e786921fc4d4f9",
}
REVISION = "5368c189c53ad0b3e8dde49133a58ae754a31fa1"

def read(root, name):
    data = (root / name).read_bytes()
    blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    if blob != FILES[name]:
        raise ValueError(f"pinned blob mismatch: {name}")
    return list(csv.DictReader(data.decode("utf-8").splitlines(keepends=True)))

def audit(root):
    operations, methods = (read(root, name) for name in FILES)
    ids = {m["method_id"] for m in methods}
    selected = [o for o in operations if o["id"] in ids]
    if len(ids) != 58 or len(methods) != 58 or len(selected) != 58 or {o["id"] for o in selected} != ids:
        raise ValueError("selection mismatch")
    counts = Counter(o["original_58_whole_use_bin"] + " | " + o["reconstruction_status"] for o in selected)
    expected = {"1 | derived":13,"2+ | derived":32,"0 | derived":7,"2+ | scope":1,"2+ | open":1,"1 | open":1,"0 | open":3}
    if counts != expected:
        raise ValueError("published census mismatch")
    return {"revision":REVISION,"input_blob_ids":FILES,"selected":58,"operations_total":len(operations),"counts":dict(counts),"status":"PASS","scope":"aggregate only; no historical re-adjudication or proof replay"}

if __name__ == "__main__":
    print(json.dumps(audit(Path(sys.argv[1])), indent=2))
