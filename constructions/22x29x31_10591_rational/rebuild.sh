#!/bin/sh
# Rebuilds 22x29x31_m10591_Q.json (2.0 MB compressed, not stored) from plan.json and certifies it exactly;
# it must be identical to the scheme certified on 2026-11-29.  Inputs are fetched into cache/ on first use.
exec "$(dirname "$0")/../../tools/py" "$(dirname "$0")/../../tools/rebuild.py" "$(dirname "$0")" "$@"
