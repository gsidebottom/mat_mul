#!/bin/sh
# Rebuilds 28x28x31_m11469_Q.json (1.7 MB compressed, not stored) from plan.json and certifies it exactly;
# it must be identical to the scheme certified on 2026-11-29.  Inputs are fetched into cache/ on first use.
exec "$(dirname "$0")/../../tools/py" "$(dirname "$0")/../../tools/rebuild.py" "$(dirname "$0")" "$@"
