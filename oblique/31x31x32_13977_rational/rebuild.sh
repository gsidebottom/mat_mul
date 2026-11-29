#!/bin/sh
# Rebuilds 31x31x32_m13977_Q.json (16.5 MB compressed, not stored) from path_1.json and certifies it exactly;
# it must be identical to the scheme certified on 2026-11-29.  Inputs are fetched into cache/ on first use.
exec "$(dirname "$0")/../../tools/py" "$(dirname "$0")/../../tools/rebuild.py" "$(dirname "$0")" "$@"
