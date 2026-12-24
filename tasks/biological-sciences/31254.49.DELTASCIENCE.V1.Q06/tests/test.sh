#!/usr/bin/env bash
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
HERE="$(cd -- "$(dirname -- "$0")" && pwd)"
rm -f "${BIOIQ_LOG_BASE:-/logs/verifier}/reward.json"
python3 "$HERE/runtime.py" grade
exec python3 "$HERE/export_metrics.py"
