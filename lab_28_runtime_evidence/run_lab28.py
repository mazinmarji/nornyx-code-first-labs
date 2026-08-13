from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

import json
from nornyx.agentic import CapabilityRequest, EvidenceRecorder
from course_common import AS_OF, fresh_work, nornyx, prepare_support_network


def main() -> None:
    # %% Design-time chain
    work = fresh_work("lab28")
    _, contract, _, lock, authorizer, context = prepare_support_network(work)
    # %% Record a decision and a matching observation
    decision = authorizer.evaluate(
        CapabilityRequest("identity.policy_advisor", "retrieve_declared_policy"),
        context=context,
    )
    recorder = EvidenceRecorder(authorizer, context, producer_id="training.lab28")
    recorder.record_decision(decision, mission_id="GOAL-SUPPORT-001")
    recorder.record_observation(
        "tool_invoked", mission_id="GOAL-SUPPORT-001",
        actor_ref="identity.policy_advisor",
        capability_ref="retrieve_declared_policy",
    )
    events = work / "runtime_events.json"
    events.write_text(json.dumps(recorder.stream(), indent=2) + "\n", encoding="utf-8")
    local = recorder.validate()
    print("RECORDER VALIDATION:", local["status"])

    # %% Validate the supplied stream from the outside
    cli = nornyx(
        "agentic-network", "evidence-validate", str(contract),
        "--events", str(events), "--lock", str(lock),
        "--as-of", AS_OF, "--strict", expected=None,
    )
    print("CLI EVIDENCE VALIDATION exit=", cli.returncode)
    # %% The proof
    assert cli.returncode == 0
    print("ANSWER: Evidence validation proves supplied records conform to the exact contract/lock/revision - not that the runtime told the truth.")


if __name__ == "__main__":
    main()
