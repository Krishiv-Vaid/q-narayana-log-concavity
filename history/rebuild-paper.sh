#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -R work outputs byline.py clarifications.py table2.py attribution.py "$tmp/"
(
  cd "$tmp"
  python3 work/journal.py
  python3 work/detail.py
  python3 byline.py
  python3 clarifications.py
  python3 table2.py
  python3 attribution.py
)
cmp "$tmp/outputs/narayana-paper.tex" ../narayana-paper.tex
echo "Regenerated manuscript exactly matches the distributed source."
