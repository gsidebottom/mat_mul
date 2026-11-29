#!/usr/bin/env python3
"""rebuild.py FOLDER [FOLDER ...] | rebuild.py --all SECTION: rebuild the scheme of a folder of oblique/ or
constructions/ whose scheme file is not stored, certify it, and check it is the scheme certified when it was found.

Every folder without a stored scheme has a rebuild.sh that calls this.  The scheme is written to
FOLDER/<shape>_m<rank>_Q.json (plain JSON, catalog layout; not tracked by git) with the log in FOLDER/rebuild.log.

What it needs, fetched on first use into cache/ (not tracked), one request per second, standard library only:
  catalog files    github.com/dronperminov/FastMatrixMultiplication at f70078cd9d1674cbc9c27e71011d4d6dff771d40
  LITA's squares   github.com/khoruzhii/lita at 472a79fbc8248423a97bebb3aacbc89e769b9b3e, schemes/kxkxk_rR.npz,
                   converted by tools/lita_npz2json.py
  external/NAME    the Sedoglavic and He schemes of external.json, converted by the converter named there
                   (see tools/fetch_external.py)
  oblique leaves   a leaf from oblique/ whose file is not stored is rebuilt first, by this program
and tools/kronexact (built with cargo if missing; ./setup.sh gets Rust and Python ready).  Every file a plan names is resolved
to a local path in a copy of the plan, which `kronexact build` (or `replay`, for oblique/) runs; kronexact checks
every Brent equation of the result exactly and rejects a corrupted copy.  Then the SHA-256 of the scheme's factors
(the bytes of the output from "u" on, which kronexact writes in one fixed form) is compared with the value in the
section's index.json, recorded from the scheme certified on 2026-11-29.

Options: --offline (use only what is in cache/ and external/), --cache DIR (default cache/ at the repository root).
Downloads are data: nothing fetched is executed; converters read it as text or arrays."""
import gzip, hashlib, json, os, re, shutil, subprocess, sys, tempfile, time, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATALOG_URL = 'https://raw.githubusercontent.com/dronperminov/FastMatrixMultiplication/f70078cd9d1674cbc9c27e71011d4d6dff771d40/'
LITA_URL = 'https://raw.githubusercontent.com/khoruzhii/lita/472a79fbc8248423a97bebb3aacbc89e769b9b3e/schemes/'
KRONEXACT = os.path.join(ROOT, 'tools', 'kronexact', 'target', 'release', 'kronexact')
args = sys.argv[1:]
OFFLINE = '--offline' in args
args = [a for a in args if a != '--offline']
CACHE = os.path.join(ROOT, 'cache')
if '--cache' in args:
    i = args.index('--cache'); CACHE = os.path.abspath(args[i + 1]); del args[i:i + 2]
_last = [0.0]


def fetch(url, dst):
    """download url to dst (once); one request per second"""
    if os.path.exists(dst):
        return dst
    if OFFLINE:
        raise SystemExit('--offline and not in the cache: ' + dst)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    time.sleep(max(0.0, 1.0 - (time.time() - _last[0])))
    print('  fetching', url, flush=True)
    tmp = dst + '.part'
    urllib.request.urlretrieve(url, tmp)
    _last[0] = time.time()
    os.replace(tmp, dst)
    return dst


def convert(tool_and_args, src, dst):
    tool, *targs = tool_and_args.split()
    r = subprocess.run([sys.executable, '-I', os.path.join(ROOT, tool), src, dst + '.part'] + targs, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit('conversion failed: %s %s\n%s' % (tool, src, r.stderr))
    os.replace(dst + '.part', dst)


def catalog_file(rel):
    return fetch(CATALOG_URL + rel, os.path.join(CACHE, 'catalog', rel))


def external_file(name):
    out = os.path.join(ROOT, 'external', name)
    if not os.path.exists(out):
        e = json.load(open(os.path.join(ROOT, 'external.json')))[name]
        raw = fetch(e['fetch'], os.path.join(CACHE, 'download', e['fetch'].rsplit('/', 1)[1]))
        os.makedirs(os.path.dirname(out), exist_ok=True)
        convert(e['convert'], raw, out)
    return out


def lita_square(name):
    """name as path_1.json writes it, kxkxk_mR_Q.json"""
    out = os.path.join(CACHE, 'lita', name)
    if not os.path.exists(out):
        k, r = re.fullmatch(r'(\d+)x\d+x\d+_m(\d+)_Q\.json', name).groups()
        npz = fetch(LITA_URL + '%sx%sx%s_r%s.npz' % (k, k, k, r), os.path.join(CACHE, 'lita', '%sx%sx%s_r%s.npz' % (k, k, k, r)))
        convert('tools/lita_npz2json.py', npz, out)
    return out


def resolve(node, base):
    """the plan node with every file named by an absolute local path, fetching or rebuilding what is missing"""
    if isinstance(node, list):
        return [resolve(x, base) for x in node]
    if not isinstance(node, dict):
        return node
    if node.get('op') == 'file':
        if 'catalog' in node:
            return {'op': 'file', 'path': catalog_file(node['catalog'])}
        p = os.path.normpath(os.path.join(base, node['here']))
        rel = os.path.relpath(p, ROOT)
        if rel.startswith('external' + os.sep):
            return {'op': 'file', 'path': external_file(rel[len('external') + 1:])}
        if not os.path.exists(p) and 'replay' in node:            # an oblique leaf whose file is not stored
            folder = os.path.dirname(p)
            plain = p[:-len('.gz')] if p.endswith('.gz') else p
            if not os.path.exists(plain):
                rebuild(folder)
            p = plain
        assert os.path.exists(p), 'missing ' + rel
        return {'op': 'file', 'path': p}
    return {k: resolve(v, base) for k, v in node.items()}


def factor_hash(path):
    """SHA-256 of the scheme's bytes from '"u":[' to the end (the factors, as kronexact writes them)"""
    h, seen, tail = hashlib.sha256(), False, b''
    with (gzip.open(path, 'rb') if path.endswith('.gz') else open(path, 'rb')) as f:
        while True:
            b = f.read(1 << 22)
            if not b:
                break
            if not seen:
                buf = tail + b
                i = buf.find(b'"u":[')
                if i < 0:
                    tail = buf[-8:]
                    continue
                seen, b = True, buf[i:]
            h.update(b)
    return h.hexdigest()


def kronexact():
    if not os.path.exists(KRONEXACT):
        cargo = shutil.which('cargo') or os.path.expanduser('~/.cargo/bin/cargo')
        if not os.path.exists(cargo):
            raise SystemExit('tools/kronexact is not built and cargo was not found: run ./setup.sh')
        print('  building tools/kronexact', flush=True)
        subprocess.run([cargo, 'build', '--release', '--locked', '--manifest-path', os.path.join(ROOT, 'tools', 'kronexact', 'Cargo.toml')], check=True)
    return KRONEXACT


def rebuild(folder):
    folder = os.path.abspath(folder)
    sec, name = os.path.basename(os.path.dirname(folder)), os.path.basename(folder)
    row = next(r for r in json.load(open(os.path.join(ROOT, sec, 'index.json'))) if r['folder'] == name)
    shape, rank = row['stored_as'], row['rank']
    out = os.path.join(folder, '%dx%dx%d_m%d_Q.json' % (*shape, rank))
    if os.path.exists(out) and factor_hash(out) == row['sha256_factors']:
        print('%s: already rebuilt, identical to the certified scheme' % os.path.relpath(folder, ROOT))
        return out
    print('%s: rebuilding <%dx%dx%d:%d>' % (os.path.relpath(folder, ROOT), *shape, rank), flush=True)
    with tempfile.TemporaryDirectory() as tmp:
        if os.path.exists(os.path.join(folder, 'plan.json')):
            plan = json.load(open(os.path.join(folder, 'plan.json')))
            plan = {k: (resolve(v, folder) if k in ('defs', 'out') else v) for k, v in plan.items()}
            pf = os.path.join(tmp, 'resolved.plan.json')
            json.dump(plan, open(pf, 'w'))
            cmd = [kronexact(), 'build', pf, out + '.part']
        else:
            pj = json.load(open(os.path.join(folder, 'path_1.json')))
            src = pj['source']
            if src == 'source_plan.json':
                plan = json.load(open(os.path.join(folder, 'source_plan.json')))
                plan = {k: (resolve(v, folder) if k in ('defs', 'out') else v) for k, v in plan.items()}
                s = os.path.join(tmp, 'source.plan.json')           # kronexact builds a source whose name ends in plan.json
                json.dump(plan, open(s, 'w'))
            elif src.startswith('catalog:'):
                s = catalog_file(src[len('catalog:'):])
            else:
                s = lita_square(src)
            cmd = [kronexact(), 'replay', s, os.path.join(folder, 'path_1.json'), out + '.part']
        with open(os.path.join(folder, 'rebuild.log'), 'w') as log:
            r = subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT, cwd=tmp)
    text = open(os.path.join(folder, 'rebuild.log')).read()
    if r.returncode != 0 or 'VERIFIES EXACTLY; corrupted copy REJECTED' not in text:
        raise SystemExit('%s: kronexact did not certify the result; see %s/rebuild.log' % (name, os.path.relpath(folder, ROOT)))
    os.replace(out + '.part', out)
    same = factor_hash(out) == row['sha256_factors']
    print('  certified exactly (rebuild.log); %s' % ('identical to the scheme certified on 2026-11-29' if same
          else 'NOT identical to the scheme certified on 2026-11-29 (still a valid scheme: kronexact certified it)'), flush=True)
    if not same:
        raise SystemExit(1)
    return out


if __name__ == '__main__':
    if not args:
        raise SystemExit(__doc__)
    if args[0] == '--all':
        sec = args[1].rstrip('/')
        args = [os.path.join(ROOT, sec, r['folder']) for r in json.load(open(os.path.join(ROOT, sec, 'index.json')))
                if not r['scheme_file']]
    for f in args:
        rebuild(f)
