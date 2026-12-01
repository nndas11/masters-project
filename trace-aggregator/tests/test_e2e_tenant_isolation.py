"""Opt-in integration check against a running collector/API with test tenants.

Start both services with TRACE_TENANT_KEYS='{"tenant-a":"token-a","tenant-b":"token-b"}'.
Run DAGGER_E2E=1 pytest tests/test_e2e_tenant_isolation.py.
"""
import os
import time
import uuid
import pytest

pytestmark = pytest.mark.skipif(os.environ.get('DAGGER_E2E') != '1', reason='Requires live stack configured with test tenants')


def test_query_isolation():
    import grpc
    import requests
    from generated import tracing_pb2, tracing_pb2_grpc
    from shared.trace_auth import client_call_metadata
    ids = {tenant: uuid.uuid4().hex for tenant in ['tenant-a','tenant-b']}
    with grpc.insecure_channel('localhost:50051') as channel:
        stub = tracing_pb2_grpc.TraceCollectorStub(channel)
        for tenant, trace_id in ids.items():
            stub.RecordSpan(tracing_pb2.AgentSpan(
                trace_id=trace_id,span_id=uuid.uuid4().hex,agent_id='isolation-check',
                start_time_ms=int(time.time()*1000),latency_ms=10,event_type='success',
                vector_clock={'isolation-check':1}),
                metadata=client_call_metadata(tenant, 'token-'+tenant[-1]),timeout=5)
    deadline = time.monotonic()+30
    while True:
        visible = {}
        for tenant in ids:
            response = requests.get('http://localhost:8000/traces',headers={
                'x-tenant-id':tenant,'Authorization':'Bearer token-'+tenant[-1]},timeout=5)
            assert response.status_code == 200,response.text
            visible[tenant] = response.text
        if all(ids[t] in visible[t] for t in ids): break
        if time.monotonic() >= deadline: pytest.fail('Traces did not become queryable within 30 seconds')
        time.sleep(0.5)
    for tenant in ids:
        other = 'tenant-b' if tenant=='tenant-a' else 'tenant-a'
        assert ids[other] not in visible[tenant]
