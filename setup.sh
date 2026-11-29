#!/bin/sh
# setup.sh: get the tools of this repository ready, on macOS or Linux.
#
#   ./setup.sh           find (or, after asking, install) what the tools need, build tools/kronexact, run a smoke test
#   ./setup.sh --yes     the same without asking (installs into your home folder only; never uses sudo)
#   ./setup.sh --check   report what is there and what is missing; install and build nothing
#
# What the tools need:
#   Python 3.8 or later with its standard library (bz2, gzip, ssl, zipfile, multiprocessing...): every tools/*.py.
#     Found among python3, python3.N and python on PATH and in the usual install folders.  If none is good enough,
#     setup offers to install uv (astral.sh, into ~/.local/bin) and a Python with it (into ~/.local/share/uv);
#     nothing system-wide is touched.  The Python found is recorded in tools/.python, and tools/py runs it; the
#     shell scripts here (rebuild.sh, check_*.sh) call tools/py.
#   Rust 1.85 or later (edition 2024) and a C linker (cc): tools/kronexact.  If cargo is missing, setup offers to
#     install it with rustup (rustup.rs, into ~/.cargo and ~/.rustup) without editing your shell profile; if it is
#     too old and rustup manages it, setup offers `rustup update stable`.  A C linker comes with Xcode's command line
#     tools on macOS (xcode-select --install) and with build-essential / gcc on Linux; setup only tells you, as
#     those need an administrator.
#   curl, for the installers above and for tools/rebuild.py's downloads (rebuild.py itself uses Python's urllib).
# Building kronexact downloads its two crates (rayon, serde_json, at the versions of Cargo.lock) from crates.io.
set -u
cd "$(dirname "$0")" || exit 1
ROOT=$(pwd)
YES=0; CHECK=0
for a in "$@"; do
  case "$a" in
    --yes|-y) YES=1 ;;
    --check) CHECK=1 ;;
    -h|--help) sed -n '2,24p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) echo "unknown option: $a (try --help)"; exit 2 ;;
  esac
done
OS=$(uname -s)
ok()   { printf '  [ok] %s\n' "$*"; }
miss() { printf '  [missing] %s\n' "$*"; }
note() { printf '  %s\n' "$*"; }
ask() {   # ask "question": yes with --yes, no with --check or without a terminal
  [ "$CHECK" = 1 ] && return 1
  [ "$YES" = 1 ] && return 0
  [ -t 0 ] || { note "(no terminal to ask; rerun with --yes to accept)"; return 1; }
  printf '  %s [y/N] ' "$1"; read -r reply; case "$reply" in y|Y|yes|YES) return 0 ;; *) return 1 ;; esac
}
fail=0

# ---------------------------------------------------------------- Python
echo "Python (3.8 or later, standard library only)"
PYCHECK='import sys
if sys.version_info < (3, 8): sys.exit(1)
import bz2, gzip, ssl, zipfile, multiprocessing, fractions, hashlib, json, urllib.request, struct, ast
print("%d.%d.%d" % sys.version_info[:3])'
good_python() {   # good_python PATH -> prints the version and succeeds if PATH is usable
  # macOS's /usr/bin/python3 is a stub that opens an installer dialog when the command line tools are absent
  if [ "$OS" = Darwin ] && [ "$1" = /usr/bin/python3 ] && ! xcode-select -p >/dev/null 2>&1; then return 1; fi
  "$1" -c "$PYCHECK" 2>/dev/null
}
PY=""
if [ -f tools/.python ] && p=$(cat tools/.python) && [ -x "$p" ] && v=$(good_python "$p"); then
  PY=$p
else
  for name in python3 python3.14 python3.13 python3.12 python3.11 python3.10 python3.9 python3.8 python; do
    for p in $(command -v "$name" 2>/dev/null) /opt/homebrew/bin/$name /usr/local/bin/$name "$HOME/.local/bin/$name" /usr/bin/$name; do
      [ -x "$p" ] || continue
      if v=$(good_python "$p"); then PY=$p; break 2; fi
    done
  done
fi
if [ -z "$PY" ] && command -v uv >/dev/null 2>&1; then   # a Python that uv installed earlier
  p=$(uv python find '>=3.8' 2>/dev/null) && v=$(good_python "$p") && PY=$p
fi
if [ -z "$PY" ]; then
  miss "no Python 3.8+ with a full standard library"
  if [ "$OS" = Darwin ]; then note "alternatives: xcode-select --install (Apple's python3), or brew install python"
  else note "alternatives: your package manager's python3 (apt install python3, dnf install python3, ...)"; fi
  if ask "Install uv and Python 3.12 into your home folder (no sudo)?"; then
    if ! command -v uv >/dev/null 2>&1 && [ ! -x "$HOME/.local/bin/uv" ]; then
      command -v curl >/dev/null 2>&1 || { miss "curl, needed to install uv"; exit 1; }
      curl -LsSf https://astral.sh/uv/install.sh | env UV_NO_MODIFY_PATH=1 sh || { echo "uv install failed"; exit 1; }
    fi
    UV=$(command -v uv 2>/dev/null || echo "$HOME/.local/bin/uv")
    "$UV" python install 3.12 && p=$("$UV" python find 3.12) && v=$(good_python "$p") && PY=$p
  fi
fi
if [ -n "$PY" ]; then
  ok "Python $v: $PY"
  if [ "$CHECK" = 0 ]; then echo "$PY" > tools/.python; note "recorded in tools/.python (tools/py runs it)"; fi
else
  fail=1
fi

# ---------------------------------------------------------------- Rust
echo "Rust (1.85 or later) and a C linker"
CARGO=$(command -v cargo 2>/dev/null || true)
[ -z "$CARGO" ] && [ -x "$HOME/.cargo/bin/cargo" ] && CARGO=$HOME/.cargo/bin/cargo
rust_ok() {   # rust_ok -> prints the rustc version and succeeds if it is at least 1.85
  rc=$(dirname "$CARGO")/rustc; [ -x "$rc" ] || rc=rustc
  rv=$("$rc" --version 2>/dev/null | awk '{print $2}') || return 1
  [ -n "$rv" ] || return 1
  echo "$rv"
  maj=${rv%%.*}; rest=${rv#*.}; min=${rest%%.*}
  [ "$maj" -gt 1 ] || [ "$min" -ge 85 ]
}
if [ -n "$CARGO" ] && rv=$(rust_ok); then
  ok "rustc $rv: $(dirname "$CARGO")"
else
  if [ -n "$CARGO" ]; then
    miss "rustc ${rv:-?} is older than 1.85"
    RUSTUP=$(dirname "$CARGO")/rustup
    if [ -x "$RUSTUP" ] && ask "Update it with rustup update stable?"; then "$RUSTUP" update stable; fi
  else
    miss "cargo (Rust)"
    if ask "Install Rust with rustup into ~/.cargo (minimal profile, shell profile left alone)?"; then
      command -v curl >/dev/null 2>&1 || { miss "curl, needed to install rustup"; exit 1; }
      curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y --profile minimal --no-modify-path \
        || { echo "rustup install failed"; exit 1; }
      CARGO=$HOME/.cargo/bin/cargo
    fi
  fi
  if [ -n "$CARGO" ] && rv=$(rust_ok); then ok "rustc $rv: $(dirname "$CARGO")"; else fail=1; fi
fi
case ":$PATH:" in *":$(dirname "${CARGO:-/x/x}"):"*) ;; *)
  [ -n "${CARGO:-}" ] && note "cargo is not on your PATH; to use it yourself: export PATH=\"$(dirname "$CARGO"):\$PATH\"" ;; esac
if command -v cc >/dev/null 2>&1 && { [ "$OS" != Darwin ] || xcode-select -p >/dev/null 2>&1; }; then
  ok "C linker: $(command -v cc)"
else
  miss "a C linker (Rust needs one to link)"
  if [ "$OS" = Darwin ]; then note "install Apple's command line tools: xcode-select --install"
  else note "install it with your package manager, e.g. sudo apt install build-essential, or sudo dnf install gcc"; fi
  fail=1
fi

# ---------------------------------------------------------------- build and smoke test
KX=tools/kronexact/target/release/kronexact
if [ "$CHECK" = 1 ]; then
  echo "kronexact"
  if [ -x "$KX" ]; then ok "built: $KX"; else miss "not built (./setup.sh builds it)"; fi
  [ $fail = 0 ] && echo "Everything needed is there." || echo "Something is missing (see above)."
  exit $fail
fi
if [ $fail != 0 ]; then echo "Setup is incomplete (see above); kronexact not built."; exit 1; fi
echo "Building tools/kronexact"
"$CARGO" build --release --locked --manifest-path tools/kronexact/Cargo.toml || { echo "build failed"; exit 1; }
ok "$KX"
echo "Smoke test"
small=$(ls -S large/*/*_m*.json.gz 2>/dev/null | tail -1)
if "$PY" tools/check_scheme.py schemes/3x3x3_23_55/3x3x3_23_55 >/dev/null 2>&1; then ok "tools/check_scheme.py on schemes/3x3x3_23_55"
else miss "tools/check_scheme.py failed on schemes/3x3x3_23_55"; fail=1; fi
if [ -n "$small" ] && "$KX" check "$small" 2>&1 | grep -q 'VERIFIES EXACTLY; corrupted copy REJECTED'; then ok "kronexact check on $small"
else miss "kronexact check failed on $small"; fail=1; fi
if [ $fail = 0 ]; then
  echo "Ready.  For example:"
  echo "  constructions/6x8x27_854_dyadic/rebuild.sh        # fetch the inputs, build, certify, compare"
  echo "  EXACT=1 tools/check_large.sh -j 8 oblique         # check every stored scheme of oblique/"
fi
exit $fail
