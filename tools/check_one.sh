#!/bin/bash
# check_one.sh SCHEME.json.gz: the checks of tools/check_large.sh for one file (tools/check_json.py, and with EXACT=1
# tools/kronexact), output in the same form.  tools/check_large.sh -j N runs N of these at a time.
cd "$(dirname "$0")/.." || exit 1
f=$1
fail=0
tools/py tools/check_json.py "$f" 2 || fail=1
if [ -n "${EXACT:-}" ]; then
  tools/kronexact/target/release/kronexact check "$f" | grep -E 'Brent equations|changed|RESULT' | sed 's/^/  /'
  [ "${PIPESTATUS[0]}" -eq 0 ] || fail=1
fi
exit $fail
