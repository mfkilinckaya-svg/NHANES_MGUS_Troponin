#!/bin/bash
# Current reproducibility entry point.
set -euo pipefail
cd "$(dirname "$0")"
if [ -f .venv/bin/activate ]; then source .venv/bin/activate; fi
exec bash run_revision.sh
