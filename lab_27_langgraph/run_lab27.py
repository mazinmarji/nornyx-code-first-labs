from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

from typing import TypedDict
from langgraph.graph import END, START, StateGraph
from nornyx.agentic import EvidenceRecorder
from nornyx_agentic_adapters import SurfaceBinding
from nornyx_agentic_adapters.langgraph import make_governed_node
from course_common import SideEffectLedger, fresh_work, prepare_support_network


# %% Graph state and the business node
class State(TypedDict):
    value: int


def main() -> None:
    # %% Set the stage - one node per ledger, bound explicitly
    work = fresh_work("lab27")
    plain_ledger = SideEffectLedger(work / "side_effects.json")
    governed_ledger = SideEffectLedger(work / "governed_side_effects.json")

    def business_node_for(ledger: SideEffectLedger):
        # Explicit binding instead of a rebound global: each graph gets a node
        # wired to its own ledger, so the counts stay independent.
        def business_node(state: State) -> State:
            ledger.record("node_executed")
            return {"value": state["value"] + 1}
        return business_node

    # Variant A: unwrapped node executes.
    # %% Variant A - the unwrapped node executes
    plain_builder = StateGraph(State)
    plain_builder.add_node("refund", business_node_for(plain_ledger))
    plain_builder.add_edge(START, "refund")
    plain_builder.add_edge("refund", END)
    print("PLAIN RESULT:", plain_builder.compile().invoke({"value": 0}))
    print("PLAIN executions=", plain_ledger.count("node_executed"))

    # Variant B: same callable, governed as a synchronous StateGraph node.
    # %% Variant B - the governed node is denied first
    _, _, _, _, authorizer, context = prepare_support_network(work)
    recorder = EvidenceRecorder.for_occurrences(
        authorizer, context, producer_id="training.lab27"
    )
    governed_node = make_governed_node(
        binding=SurfaceBinding(
            surface="node.refund",
            identity_ref="identity.policy_advisor",
            capability_ref="propose_refund_under_limit",
        ),
        authorizer=authorizer,
        context=context,
        recorder=recorder,
        mission_id="GOAL-SUPPORT-001",
        action=business_node_for(governed_ledger),
    )
    builder = StateGraph(State)
    builder.add_node("refund", governed_node)
    builder.add_edge(START, "refund")
    builder.add_edge("refund", END)
    try:
        builder.compile().invoke({"value": 0})
    except Exception as exc:
        print("GOVERNED NODE denied:", type(exc).__name__)
    print("GOVERNED executions=", governed_ledger.count("node_executed"))
    # %% The proof
    assert plain_ledger.count("node_executed") == 1
    assert governed_ledger.count("node_executed") == 0
    print("ANSWER: The supported LangGraph adapter governs synchronous wrapped nodes using public execution metadata.")


if __name__ == "__main__":
    main()
