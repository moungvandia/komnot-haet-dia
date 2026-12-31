#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
out="${1:-$root/fonts/ttf}"
python_bin="${PYTHON:-python3}"
mkdir -p "$out"
for style in Regular Bold; do
  "$python_bin" "$root/tools/build.py" --style "$style" --output "$out/KomnotHaetDia-$style.ttf"
done
