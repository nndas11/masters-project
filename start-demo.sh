#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT/trace-aggregator"
# A project-local Docker config avoids stale Desktop helpers on Colima machines.
if [[ -S "$HOME/.colima/default/docker.sock" ]]; then
  mkdir -p .runtime/docker
  if [[ ! -f .runtime/docker/config.json ]]; then printf '{}\n' > .runtime/docker/config.json; fi
  export DOCKER_CONFIG="$PWD/.runtime/docker"
  export DOCKER_HOST="unix://$HOME/.colima/default/docker.sock"
fi
exec ./run.sh "$@"
