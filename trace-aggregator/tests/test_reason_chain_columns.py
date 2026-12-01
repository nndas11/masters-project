from unittest.mock import Mock
from engine.dag import Span, reconstruct_dag
from engine.worker import Decision, _write_decision_edges


def test_reason_chain_keeps_tenant_and_column_alignment():
    spans = [Span('s1','','agent',{'agent':1},'llm',10,20,100,1000)]
    decision = Decision('trace','decision','s1','agent','tool_select','tool',0.8,
                        'Choose tool',[], '[]',1000,'{}')
    client = Mock()
    _write_decision_edges(client,'tenant','trace',[decision],spans,reconstruct_dag(spans))
    chain = next(call for call in client.insert.call_args_list if call.args[0]=='tracing.decision_reason_chains')
    columns = chain.kwargs['column_names']
    for row in chain.args[1]:
        assert len(row)==len(columns)
        values=dict(zip(columns,row))
        assert values['tenant_id']=='tenant'
        assert values['trace_id']=='trace'
        assert values['decision_id']=='decision'
        assert values['chain_rank']==1
        assert values['confidence']==0.8
        assert values['impact_latency_ms']==100
