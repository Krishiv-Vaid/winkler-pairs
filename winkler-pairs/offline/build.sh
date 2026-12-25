#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp offline/tectonic-format-paper.tex offline/offline.tex main.tex "$work/"
cd "$work"
shasum -a 256 tectonic-format-paper.tex offline.tex | shasum -a 256 | cut -d' ' -f1 > SHA256SUM
export TECTONIC_CACHE_DIR="$work/cache"
tectonic -b "$work" -f paper -p main.tex
cd - >/dev/null
cp "$work/main.pdf" winkler-pairs.pdf
