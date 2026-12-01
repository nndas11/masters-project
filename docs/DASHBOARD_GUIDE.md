# Dashboard guide

- Traces: stored workflow executions. Filters show all, clean or error runs. Live mode
  streams newly reconstructed trace updates from the API.
- Trace ID: identifier shared by spans and decisions belonging to one workflow.
- Spans: records of instrumented Python node execution, not complete chat transcripts.
- Total latency: this implementation sums span durations; parallel spans can overlap,
  so this is not the end-to-end wall-clock duration or a validated critical path.
- Tokens: mock counts in offline mode; not billed real-model usage.
- Timeline: span start times and elapsed durations. Parallel branches overlap.
- DAG: dependencies reconstructed from explicit parents and vector clocks. A fan-in
  may appear through inferred links; current visualization has tree-style limitations.
- Decisions: structured selected actions, confidence, rationale and candidates emitted
  by the agents. Offline rationale/confidence is demo data, not calibrated probability.
- Root-cause tab: links decisions to downstream impact; this is diagnostic evidence,
  not a controlled causal experiment.
- Outputs: returned mock research/code/review text, where captured.
- Blame: weighted contribution ranking, not a certainty about the originating fault.
  The detail score uses 50% summed-latency share, 30% token share and 20% error share.
- Global Blame: cross-trace contribution leaderboard with model/time-window controls.
- Incidents/SLO: optional worker-backed views, outside the basic demo launch path.
