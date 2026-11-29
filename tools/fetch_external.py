#!/usr/bin/env python3
"""fetch_external.py [--from DIR] [NAME ...]: the downloaded schemes that plans of constructions/ use.

external.json (repository root) maps each file name to its URL ("fetch") and its converter ("convert", a tool in
tools/ with its arguments).  This script downloads every file (or only the NAMEs given), converts it into
external/NAME (not tracked) and leaves the check to kronexact: `kronexact build constructions/X/plan.json OUT`
certifies the result whatever the inputs were.  With --from DIR the downloads are read from DIR (file name = the
last part of the URL) instead of the network.  Sources: Sedoglavic's tensor files (fmm.univ-lille.fr) and He's
schemes (github.com/heht24-cyber/fmm-oblique-records at 8822c8e); neither states a licence, so they are not stored
here.  The converters evaluate the files as data; nothing in them is executed."""
import json, os, subprocess, sys, tempfile, time, urllib.request

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[1:]
src_dir = None
if args[:1] == ['--from']:
    src_dir, args = args[1], args[2:]
ext = json.load(open(os.path.join(root, 'external.json')))
names = args or sorted(ext)
os.makedirs(os.path.join(root, 'external'), exist_ok=True)
fail = 0
with tempfile.TemporaryDirectory() as tmp:
    for name in names:
        e = ext[name]
        out = os.path.join(root, 'external', name)
        if os.path.exists(out):
            continue
        base = e['fetch'].rsplit('/', 1)[1]
        if src_dir:
            raw = os.path.join(src_dir, base)
        else:
            raw = os.path.join(tmp, base)
            urllib.request.urlretrieve(e['fetch'], raw)
            time.sleep(1)                                    # one request per second
        tool, *targs = e['convert'].split()
        r = subprocess.run([sys.executable, '-I', os.path.join(root, tool), raw, out] + targs, capture_output=True, text=True)
        print(name, 'ok' if r.returncode == 0 else 'FAILED: ' + r.stderr.strip().splitlines()[-1])
        fail |= r.returncode != 0
sys.exit(fail)
