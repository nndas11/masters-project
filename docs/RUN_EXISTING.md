# Run the application

## Already configured on this laptop

Python 3.11 virtual environment, React dependencies, protobuf stubs, Docker CLI,
Compose, Colima and the ClickHouse image have been installed. Colima is a local
container runtime; Docker Desktop is not required.

From the repository root:

```bash
colima start --cpu 2 --memory 4 --disk 20
./start-demo.sh
```

Open http://localhost:5173. API documentation: http://localhost:8000/docs.
The launcher starts ClickHouse, ensures the schema, and starts collector, worker, API and UI.
It automatically activates trace-aggregator/.venv. Keep its terminal open.

Another terminal in the repository root:

```bash
./demo-scenario.sh success
./demo-scenario.sh failure
```

Each command executes one workflow. Optional second argument is run count (1–20):
`./demo-scenario.sh success 3`. Seed is fixed at 2026; runtimes vary with scheduling.
A success has four spans; controlled coder failure has three and no reviewer span.
Do not source .env.local: offline mode is explicitly selected by the scenario script.

## Clean-machine setup

Requires Python 3.11, Node.js 18+, and a running Docker-compatible runtime with Compose.
On macOS, Colima can be installed with `brew install colima docker docker-compose`.

```bash
cd trace-aggregator
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
bash scripts/compile_proto.sh
cd ui
npm ci
cd ../..
./start-demo.sh
```

Alternatively use `uv venv --python 3.11 .venv` followed by
`uv pip install --python .venv/bin/python -r requirements.txt` within trace-aggregator/.
For tests also install pytest and pytest-asyncio in that environment.

## Shutdown

Ctrl-C in the launcher stops application processes. ClickHouse remains running and its
named volume preserves traces. To stop the local container runtime: `colima stop`.
Do not use `docker compose down -v` unless deliberately deleting all trace data.

## Troubleshooting

- Port 5173 shows the wrong app: use the URL printed by the launcher. Avoid starting
  duplicate launchers; check .logs/ui.log if necessary.
- New trace takes a few seconds: collector batches and worker polls every two seconds.
  Reload the trace detail after reconstruction.
- Colima not running: run `colima start`; then restart the launcher.
- Stale Docker Desktop credential helper: start-demo.sh uses a project-local Docker config
  and Colima's socket when available. No global Docker configuration is overwritten.
- Inspect trace-aggregator/.logs/{collector,engine,api,ui}.log for service errors.
- SLO and Incidents: these are advanced views. Their separate workers are not started by
  this demo launcher; empty views do not mean those checks have run.
- No internet during presentation: application and mock agent execution are local;
  external Google fonts may fall back to system fonts.
