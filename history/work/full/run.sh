#!/bin/sh
set -eu
cd "$(dirname "$0")"
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
for name in integrate local proof verify_layers
do
  "${CXX:-c++}" -std=c++17 -O3 -ffp-contract=off -fno-fast-math -pthread "$name.cpp" -o "$dir/$name"
  "$dir/$name" 64
done
