from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

import json
from nornyx.agentic import CapabilityRequest, EvaluationContext, EvidenceRecorder
from course_common import SUPPORT_REVISION, fresh_work, prepare_support_network, print_decision


def main() -> None:
    # %% Design-time chain
    work = fresh_work("lab25")
    _, _, _, _, authorizer, context = prepare_support_network(work)

    # %% Three decisions - allowed, denied, wrong revision
    allowed = authorizer.evaluate(
        CapabilityRequest("identity.policy_advisor", "retrieve_declared_policy"),
        context=context,
    )
    denied = authorizer.evaluate(
        CapabilityRequest("identity.policy_advisor", "propose_refund_under_limit"),
        context=context,
    )
    wrong_revision = authorizer.evaluate(
        CapabilityRequest("identity.policy_advisor", "retrieve_declared_policy"),
        context=EvaluationContext(
            decision_at=context.decision_at,
            observed_subject_revision="git:" + "0" * 40,
        ),
    )
    print_decision("allowed", allowed)
    print_decision("denied", denied)
    print_decision("wrong revision", wrong_revision)

    # %% Record what happened, then validate the stream
    recorder = EvidenceRecorder(authorizer, context, producer_id="training.lab25")
    recorder.record_decision(allowed, mission_id="GOAL-SUPPORT-001")
    recorder.record_observation(
        "tool_invoked", mission_id="GOAL-SUPPORT-001",
        actor_ref="identity.policy_advisor",
        capability_ref="retrieve_declared_policy",
    )
    report = recorder.validate()
    (work / "runtime_events.json").write_text(
        json.dumps(recorder.stream(), indent=2) + "\n", encoding="utf-8"
    )
    print("EVIDENCE VALIDATION STATUS:", report["status"])
    # %% The proof
    assert allowed.allowed and not denied.allowed
    assert wrong_revision.code.value == "REVISION_MISMATCH"
    print("ANSWER: The SPI is a deterministic PDP-like decision interface; it executes no business action by itself.")


if __name__ == "__main__":
    main()
