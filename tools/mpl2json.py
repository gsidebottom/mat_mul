#!/usr/bin/env python3
"""mpl2json.py IN_tensor.mpl[.bz2] OUT.json: Sedoglavic's Maple tensor file -> catalog JSON (u on A row-major,
v on B row-major, w on C^T, i.e. index k * n0 + i).

The file defines Tensor := TriadSet([Triad([U, V, W]), ...]) with U n x m, V m x p, W p x n, and checks
A.B = sum_i Trace(U_i^T A) Trace(V_i^T B) W_i^T, so W row-major is exactly the catalog's w.
Entries are small arithmetic expressions ("-1*1", "-0+1", "1/2"); they are evaluated by a recursive-descent
parser over Fractions (numbers, + - * / ^, parentheses). Nothing in the file is executed."""
import bz2, json, re, sys
from fractions import Fraction


SEED = int(sys.argv[sys.argv.index('--seed') + 1]) if '--seed' in sys.argv else 1  # options: --seed S, --no-merge
PARAMS = {}


def param(name):
    """free parameters of a parametric family (a11, a32, ...): a fixed nonzero small integer per (name, seed);
    any choice that avoids a zero denominator gives a valid scheme, and kronexact check decides."""
    if name not in PARAMS:
        import hashlib
        h = int(hashlib.sha256(('%s/%d' % (name, SEED)).encode()).hexdigest(), 16)
        PARAMS[name] = Fraction((h % 3 + 1) * (1 if (h >> 8) % 2 else -1))
    return PARAMS[name]


def ev(s):
    toks = re.findall(r'\*\*|\d+|[A-Za-z_]\w*|[-+*/^()]', s.replace(' ', ''))
    assert ''.join(toks) == s.replace(' ', ''), 'unexpected characters in entry %r' % s
    toks = ['^' if t == '**' else t for t in toks]  # Maple's ** is ^
    pos = [0]

    def peek():
        return toks[pos[0]] if pos[0] < len(toks) else None

    def take():
        pos[0] += 1
        return toks[pos[0] - 1]

    def expr():
        v = term()
        while peek() in ('+', '-'):
            v = v + term() if take() == '+' else v - term()
        return v

    def term():
        v = factor()
        while peek() in ('*', '/'):
            v = v * factor() if take() == '*' else v / factor()
        return v

    def factor():
        if peek() == '-':
            take(); return -factor()
        if peek() == '+':
            take(); return factor()
        b = atom()
        if peek() == '^':
            take(); e = factor(); assert e.denominator == 1; return b ** int(e)
        return b

    def atom():
        t = take()
        if t == '(':
            v = expr(); assert take() == ')'; return v
        if t[0].isalpha() or t[0] == '_':
            return param(t)
        assert t.isdigit(), 'bad token %r in %r' % (t, s)
        return Fraction(int(t))

    v = expr()
    assert pos[0] == len(toks), 'trailing tokens in %r' % s
    return v


def main():
    src, out = sys.argv[1:3]  # [--seed S] picks the parameter values
    raw = open(src, 'rb').read()
    text = (bz2.decompress(raw) if src.endswith('.bz2') else raw).decode('ascii')
    body = text[text.index('Tensor:='):].replace('\\\n', '').replace('\n', '').replace('\r', '')  # Maple wraps long lines
    body = body[:body.index(']):') + 3]
    mats = re.findall(r'Matrix\((\d+), (\d+), \[\[(.*?)\]\]\)', body)
    assert len(mats) % 3 == 0 and mats, 'matrix count %d' % len(mats)
    assert body.count('Triad(') == len(mats) // 3
    def flat(r, c, s):
        rows = s.split('],[')
        assert len(rows) == int(r)
        out = []
        for row in rows:
            es = row.split(',')
            assert len(es) == int(c)
            out += [ev(e) for e in es]
        return out
    U, V, W = [], [], []
    dims = None
    for i in range(0, len(mats), 3):
        (r1, c1, s1), (r2, c2, s2), (r3, c3, s3) = mats[i:i + 3]
        d = (int(r1), int(c1), int(c2))
        assert (int(r2), int(r3), int(c3)) == (int(c1), int(c2), int(r1)), 'inconsistent triad shapes'
        assert dims in (None, d)
        dims = d
        u, v, w = flat(r1, c1, s1), flat(r2, c2, s2), flat(r3, c3, s3)
        if any(u) and any(v) and any(w):  # a triad with a zero factor contributes nothing
            U.append(u); V.append(v); W.append(w)
    # merge products whose u and v factors agree up to scale: c u (x) d v (x) w == u (x) v (x) (c d w).
    # --no-merge keeps every product as written (the first version of this converter, used for most files)
    if '--no-merge' not in sys.argv:
        def norm(x):
            f = next(e for e in x if e)
            return tuple(e / f for e in x), f
        acc, order = {}, []
        for u, v, w in zip(U, V, W):
            (nu, cu), (nv, cv) = norm(u), norm(v)
            k = (nu, nv)
            if k not in acc:
                acc[k] = [Fraction(0)] * len(w); order.append(k)
            acc[k] = [a + cu * cv * b for a, b in zip(acc[k], w)]
        merged = len(U) - len(order)
        U, V, W = [], [], []
        for k in order:
            if any(acc[k]):
                U.append(list(k[0])); V.append(list(k[1])); W.append(acc[k])
        if merged:
            print('merged %d products sharing u and v' % merged)
    enc = lambda x: int(x) if x.denominator == 1 else '%d/%d' % (x.numerator, x.denominator)
    sp = lambda rows: [[{'index': j, 'value': enc(x)} for j, x in enumerate(r) if x] for r in rows]
    json.dump({'n': list(dims), 'm': len(U), 'u': sp(U), 'v': sp(V), 'w': sp(W),
               'source': 'Sedoglavic fmm.univ-lille.fr ' + src.split('/')[-1],
               'parameters': {k: str(v) for k, v in sorted(PARAMS.items())}}, open(out, 'w'))
    print('%s: <%dx%dx%d:%d>' % (src.split('/')[-1], *dims, len(U)))


main()
