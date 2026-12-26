"""Run fnirs_bids.convert with the bundled census inputs and a local download of the release."""
import argparse, json, os, sys
ap = argparse.ArgumentParser()
for k in ('--id', '--source', '--inputs', '--out', '--work', '--config', '--commit'):
    ap.add_argument(k, required=k not in ('--config',))
a = ap.parse_args()
sys.path.insert(0, os.getcwd())
from fnirs_bids import convert as C
plan = json.load(open(os.path.join(a.inputs, 'plan_row.json')))
row = json.load(open(os.path.join(a.inputs, 'census_row.json')))
old = plan['local_path'].rstrip('/')
src = os.path.abspath(a.source)
def reroot(x):
    if isinstance(x, str):
        return x.replace(old, src)
    if isinstance(x, list):
        return [reroot(v) for v in x]
    if isinstance(x, dict):
        return {k: reroot(v) for k, v in x.items()}
    return x
plan = reroot(plan); row = reroot(row)
from fnirs500.census import measure_record
from collections import Counter
meas = measure_record(dict(row, target_dir=src))
counts = Counter(r["fp"] for r in meas["recordings"])
if len(meas["recordings"]) != 180 or len(counts) != 98 or sum(v == 1 for v in counts.values()) != 50:
    raise ValueError("Expected the original Zenodo release with 50 unique recordings out of 180.")
meas.pop("readme", None)
meas.pop("names_sample", None)
for recording in meas["recordings"]:
    recording.pop("meta", None)
C.load_plan = lambda pid: plan
C.load_row = lambda cid: row
C.load_measure = lambda cid: meas
argv = ['--id', a.id, '--out', a.out, '--work', a.work, '--commit', a.commit, '--limit', '0']
if a.config and os.path.exists(a.config):
    argv += ['--config', a.config]
sys.exit(C.main(argv))
