#!/usr/bin/env bash
# First-run setup. Call this once after cloning. Idempotent.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

echo "→ Installing Python deps..."
pip install -r requirements.txt

echo "→ Compiling proto..."
bash scripts/compile_proto.sh

echo "→ Starting ClickHouse..."
docker compose up -d

echo "→ Waiting for ClickHouse..."
ready=false
for i in $(seq 1 60); do
  if docker inspect --format='{{.State.Health.Status}}' trace_aggregator_db 2>/dev/null | grep -q healthy; then
    ready=true
    break
  fi
  sleep 1
done
if ! $ready; then echo "ClickHouse not healthy; inspect docker compose logs" >&2; exit 1; fi

echo "→ Installing UI dependencies..."
(cd ui && npm ci)

echo "→ Initializing schema..."
python -m db.init_db

echo
echo "✅ Bootstrap complete. Open three terminals and run:"
echo "   1) python -m collector.server"
echo "   2) python -m engine.worker"
echo "   3) uvicorn api.main:app --reload --port 8000"
echo
echo "   Then in a fourth terminal: python -m demo.pipeline"
