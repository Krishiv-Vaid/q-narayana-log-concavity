#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
start=$(date +%s)
export JOBS=${JOBS:-3}
CXX=${CXX:-c++}
"$CXX" --version | head -1
echo "JOBS=$JOBS"
if [ -z "${FLINT_LIBS:-}" ]; then
 if command -v pkg-config >/dev/null && pkg-config --exists flint; then
    CPPFLAGS="${CPPFLAGS:-} $(pkg-config --cflags flint)"
    FLINT_LIBS="$(pkg-config --libs flint) -lmpfr -lgmp"
 else
    FLINT_LIBS="-lflint -lmpfr -lgmp"
 fi
fi
for program in integrate local proof verify_layers; do
    echo "$program"
    libs=$FLINT_LIBS
    if [ "$program" = verify_layers ]; then libs=""; fi
    "$CXX" -O3 -std=c++17 -pthread ${CPPFLAGS:-} "$program.cpp" ${LDFLAGS:-} $libs -o "$tmp/$program"
    begin=$(date +%s)
    "$tmp/$program"
    echo "$program elapsed $(( $(date +%s) - begin )) s"
done
echo "Total with compilation $(( $(date +%s) - start )) s"
