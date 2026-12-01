# DAGger — Masters Project

Debugging and observability for asynchronous multi-agent workflows.
The first demo runs the complete existing application: LangGraph agents → Python SDK →
gRPC collector → ClickHouse → reconstruction/analysis worker → FastAPI → React dashboard.

## Run the demo

From this repository root, after setup:

```bash
./start-demo.sh
```

Open http://localhost:5173. Leave the server terminal running.
In another terminal, from the same repository root:

```bash
./demo-scenario.sh success
./demo-scenario.sh failure
```

These execute actual instrumented LangGraph nodes. LLM responses, token counts and
injected coder errors are mocked in offline mode; no API key is required. Spans and
decisions are generated during execution, sent over gRPC, stored in ClickHouse, and
reconstructed by the worker. Refresh a trace detail after a few seconds if necessary.

## Demo sequence

1. Run success: inspect four agents, parallel research/coder branches, reviewer join,
   decisions, timeline, outputs and contribution scores.
2. Run failure: inspect the coder error, missing reviewer execution and recorded error decision.
3. Explain weighted contribution scores and their limits. The highest contributor is
   not necessarily the agent with the injected fault.

## Documentation

- [Presentation and talking points](docs/DEMO_PLAN.md)
- [Setup and troubleshooting](docs/RUN_EXISTING.md)
- [What the dashboard shows](docs/DASHBOARD_GUIDE.md)
- [Implementation scope](docs/PROVENANCE.md)

## Validation

```bash
cd trace-aggregator
source .venv/bin/activate
python -m pytest tests -q
cd ui
npm run build
npm test -- --maxWorkers=2 --minWorkers=1
```

The current prototype uses custom gRPC/vector clocks, ClickHouse and React. The planned
OTLP/PostgreSQL integration, full workbook diagnostic model and independent evaluation
are not claimed complete by this demo.
