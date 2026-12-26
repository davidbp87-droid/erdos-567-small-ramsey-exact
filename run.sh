#!/bin/sh
set -e
cd "$(dirname "$0")"
python3 code/verify.py
if command -v drat-trim >/dev/null 2>&1; then
  for spec in "H5 H5 10" "H5 K3 9" "H5 K4 14" "K33 K3 12"; do
    set -- $spec
    drat-trim "data/ram_$1_$2_$3.cnf" "data/proof_$1_$2_$3.drat" | grep -a "s VERIFIED"
  done
else
  echo "drat-trim not found: DRAT logs in logs/ (s VERIFIED at build time)"
fi
echo "RUN OK"
