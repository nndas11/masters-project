#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT/trace-aggregator"
source .venv/bin/activate
export DEMO_MODE=true
python -m demo.pipeline --scenario "${1:-success}" --runs "${2:-1}" --seed 2026
