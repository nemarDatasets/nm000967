#!/usr/bin/env bash
# Re-run the BIDS conversion of zenodo_15186569 from a local download of the release (converter commit 5333f6fab6).
# usage: SOURCE_DIR=<release files> bash code/conversion/run.sh <deposit root (this dataset)> <new output dir> [work dir]
# SOURCE_DIR holds the files of version 1.0.0 of the release, https://doi.org/10.5281/zenodo.19442640 (not part of this repository).
# Needs python 3.12 with code/conversion/requirements.txt. The converter reads the census record of the release
# (code/conversion/inputs/); reproduce.py points it at SOURCE_DIR. Archives are staged (extracted) into the work dir. Output is a new BIDS tree; compare with this one.
set -euo pipefail
ROOT=$(cd "$1" && pwd); OUT=$2; WORK=${3:-$(mktemp -d)}
HERE=$ROOT/code/conversion
cd "$HERE/scripts"
python "$HERE/reproduce.py" --id zenodo_15186569 --source "${SOURCE_DIR:?set SOURCE_DIR to the downloaded release files}" --inputs "$HERE/inputs" \
  --out "$OUT" --work "$WORK" --config "fnirs_bids/configs/zenodo_15186569.json" --commit 5333f6fab6
