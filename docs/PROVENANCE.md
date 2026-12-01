# Implementation scope

This repository combines an existing distributed-tracing implementation with
DAGger-specific demonstration and integration work. It is not a claim that all
components were newly implemented for this milestone.

The main application is trace-aggregator/: LangGraph, instrumented Python agents,
gRPC collector, ClickHouse, reconstruction/analysis worker, FastAPI and React.
The primary presentation runs the instrumented application, not a fixture viewer.

The current application uses custom gRPC and vector clocks, not OTLP;
ClickHouse, not the planned PostgreSQL store; React, not the planned Streamlit UI.
Full workbook conformance, independent evaluation and graph revisions remain future work.
Personal author information is omitted from this repository's documentation.
