# First demo plan — actual application

## Goal

Show one successful and one deliberately failed multi-agent execution passing through
the real tracing pipeline. Explain what the system captured and how it helps debugging.
This is an initial prototype demonstration, not a claim of full workbook completion.

## Preparation

1. Start Colima if needed: `colima start --cpu 2 --memory 4 --disk 20`.
2. Start the stack with `./start-demo.sh` from the repository root.
3. Open http://localhost:5173 and leave the launcher terminal open.
4. In another terminal, run `./demo-scenario.sh success` and `./demo-scenario.sh failure`.
5. Allow several seconds for collector flush and worker reconstruction.
6. Verify clean and error runs appear. Open each once and inspect decisions and DAG.
7. Keep API docs at http://localhost:8000/docs available as supporting evidence.

## Six-minute walkthrough

| Time | Action | Explanation |
|---|---|---|
| 0:00–0:45 | Explain the problem | Parallel agent work makes logs hard to follow; DAGger captures spans and decisions across the workflow. |
| 0:45–1:15 | Explain execution path | LangGraph → SDK → gRPC collector → ClickHouse → worker → FastAPI → React. LLM responses are mocked; telemetry transport and analysis run for real. |
| 1:15–2:45 | Execute success, open new clean trace | Four Python nodes execute. Orchestrator dispatches research and coder in parallel; reviewer runs after their work. Show timeline, graph, decisions and outputs. |
| 2:45–4:15 | Execute failure, open new error trace | Coder raises the controlled import error. SDK records error span and decision; reviewer does not run. Show error badge and coder's halt decision. |
| 4:15–5:15 | Inspect contribution breakdown | Latency, tokens and error counts form a weighted ranking. A slower/token-heavy research agent may rank above the failing coder. The score is not proof of root cause. |
| 5:15–6:00 | Explain next steps | Integrate planned OTLP/PostgreSQL architecture, explicit provenance/completeness and graph revisions, validate critical-path and blame algorithms, then team clustering/search integration. |

## Expected behavior

Success: four spans, no errors, four agent decisions, parallel research/coder lanes,
reviewer output. Failure: three spans, one coder error, four decisions including halt,
no reviewer. Exact durations and token counts are demo values and should not be
reported as production measurements or research results.

## What is real and what is mocked

Real: Python node execution, LangGraph scheduling, elapsed span durations, SDK calls,
gRPC transmission, batching/WAL, ClickHouse writes, reconstruction, decision-edge
storage, API queries, dashboard rendering.

Mocked: research text, generated code/review, LLM token counts, decision rationale and
confidence examples, LLM waiting time and controlled error. The 'tool_select' events
are recorded choices; no actual external search engine or coding tool is invoked.

## Questions

**Where do traces come from?** The instrumentation decorator records node starts,
completion/errors, IDs, clocks and returned metadata during each actual execution.

**Where are agents?** Python functions in trace-aggregator/demo/pipeline.py. They are
orchestrator, research, coder and reviewer nodes in a LangGraph workflow.

**Where are tools?** Offline mode simulates the selected operations. It does not call
real search APIs or execute generated code. Do not present decision labels as proof
that an external tool was used.

**Is this full DAGger?** No. The running implementation uses custom gRPC, ClickHouse
and React. Full OTLP/PostgreSQL integration, graph revisions, independent evaluation,
clustering and semantic search are subsequent work.

**Can I show Incidents/SLO?** Keep the first demonstration focused on Traces and Blame.
Their separate evaluation workers are not part of this launch sequence.

## Recovery

If the browser fails, reload localhost:5173. If services fail, inspect .logs in
trace-aggregator/, stop the launcher with Ctrl-C, then restart. Traces persist in
ClickHouse. Avoid deleting the Docker volume. Keep the terminal commands visible so
the professor can see an execution produce a new trace.
