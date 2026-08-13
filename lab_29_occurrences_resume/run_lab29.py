from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

from nornyx.agentic import CapabilityRequest, EvidenceRecorder, RuntimeOccurrence
from course_common import fresh_work, prepare_support_network


def main() -> None:
    # %% Design-time chain
    work = fresh_work("lab29")
    _, _, _, _, authorizer, context = prepare_support_network(work)
    recorder = EvidenceRecorder.for_occurrences(
        authorizer, context, producer_id="training.lab29"
    )
    request = CapabilityRequest("identity.policy_advisor", "retrieve_declared_policy")

    # %% First occurrence
    occurrence1 = RuntimeOccurrence("node.policy", "visit-001", 1)
    decision1 = authorizer.evaluate(request, context=context)
    recorder.record_occurrence_decision(
        decision1, mission_id="GOAL-SUPPORT-001", occurrence=occurrence1
    )
    recorder.record_occurrence_observation(
        "tool_invoked", mission_id="GOAL-SUPPORT-001", occurrence=occurrence1,
        actor_ref="identity.policy_advisor",
        capability_ref="retrieve_declared_policy",
    )
    first_stream = recorder.stream()
    print("FIRST STREAM status=", recorder.validate()["status"])

    # %% Resume the stream and record a second occurrence
    resumed = EvidenceRecorder.resume(
        authorizer, context, first_stream,
        producer_id="training.lab29",
    )
    occurrence2 = RuntimeOccurrence("node.policy", "visit-002", 1)
    decision2 = authorizer.evaluate(request, context=context)
    resumed.record_occurrence_decision(
        decision2, mission_id="GOAL-SUPPORT-001", occurrence=occurrence2
    )
    resumed.record_occurrence_observation(
        "tool_invoked", mission_id="GOAL-SUPPORT-001", occurrence=occurrence2,
        actor_ref="identity.policy_advisor",
        capability_ref="retrieve_declared_policy",
    )
    print("RESUMED CUMULATIVE status=", resumed.validate()["status"])
    print("events before=", len(first_stream["events"]),
          "after=", len(resumed.stream()["events"]))
    print("ANSWER: Occurrence identity distinguishes repeated work and resume continues a validated cumulative stream.")


if __name__ == "__main__":
    main()
