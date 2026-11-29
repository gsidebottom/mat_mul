#!/bin/bash
# Check every scheme in large/, or in the folder named as the argument (compressed JSON, catalog layout with sparse rows).
#   tools/check_large.sh              # tools/check_json.py: random matrices modulo four primes (standard library)
#   EXACT=1 tools/check_large.sh      # also tools/kronexact: every Brent equation in exact integers
#                                     # (build once: cargo build --release --manifest-path tools/kronexact/Cargo.toml)
#   tools/check_large.sh products     # the same for products/
#   tools/check_large.sh -j 10 oblique   # ten files at a time (tools/check_one.sh each); output in file order
cd "$(dirname "$0")/.." || exit 1
jobs=1
if [ "${1:-}" = "-j" ]; then jobs=$2; shift 2; fi
dir=${1:-large}
fail=0
if [ "$jobs" -gt 1 ]; then
  tmp=$(mktemp -d)
  ls "$dir"/*/*x*x*_m*.json.gz | xargs -P "$jobs" -I{} sh -c 'f="{}"; tools/check_one.sh "$f" > "$0/$(echo "$f" | tr / _).log" 2>&1 || echo "$f" >> "$0/FAILED"' "$tmp"
  for f in "$dir"/*/*x*x*_m*.json.gz; do cat "$tmp/$(echo "$f" | tr / _).log"; done
  [ -e "$tmp/FAILED" ] && fail=1
  rm -r "$tmp"
else
  for f in "$dir"/*/*x*x*_m*.json.gz; do
    tools/check_one.sh "$f" || fail=1
  done
fi
name=$(echo "$dir" | tr a-z A-Z)
[ $fail -eq 0 ] && echo "ALL $name SCHEMES PASS" || { echo "SOME $name SCHEME FAILED"; exit 1; }
