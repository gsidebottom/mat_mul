#!/usr/bin/env python3
"""he2json.py IN.json.gz OUT.json VARIANT: He's layout (u_sparse/v_sparse/w_sparse as [[index, value], ...] per
product, a common "denominator" D) -> catalog JSON. VARIANT = SCALE:WLAYOUT with SCALE in none,u,v,w (which factor
is divided by D) and WLAYOUT in ct (index k*n0+i, the catalog's) or c (index i*n2+k). The right variant is the
one kronexact check verifies (none:c for the schemes used here)."""
import gzip, json, sys
from fractions import Fraction
src, out, var = sys.argv[1:4]
scale, wl = var.split(':')
d = json.load(gzip.open(src, 'rt'))
n0, n1, n2 = d['n']; D = Fraction(d.get('denominator', 1))
def conv(rows, key):
    res = []
    for r in rows:
        row = []
        for i, x in r:
            x = Fraction(str(x))
            if scale == key:
                x /= D
            if key == 'w' and wl == 'c':
                a, k = divmod(i, n2); i = k * n0 + a
            row.append((i, x))
        row.sort()
        res.append([{'index': i, 'value': (int(x) if x.denominator == 1 else '%d/%d' % (x.numerator, x.denominator))}
                    for i, x in row if x])
    return res
json.dump({'n': d['n'], 'm': d['m'], 'u': conv(d['u_sparse'], 'u'), 'v': conv(d['v_sparse'], 'v'),
           'w': conv(d['w_sparse'], 'w'), 'source': 'He fmm-oblique-records 8822c8e ' + src.split('/')[-1],
           'variant': var}, open(out, 'w'))
