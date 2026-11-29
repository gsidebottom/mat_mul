#!/bin/sh
# Rebuilds 25x28x28_m9541_Q.json (13.3 MB compressed, not stored) from path_1.json and certifies it exactly;
# it must be identical to the scheme certified on 2026-11-29.  Inputs are fetched into cache/ on first use.
exec "$(dirname "$0")/../../tools/py" "$(dirname "$0")/../../tools/rebuild.py" "$(dirname "$0")" "$@"
