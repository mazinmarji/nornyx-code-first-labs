from __future__ import annotations

from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

import json
from nornyx.agentic import (
    ApprovalAssertion,
    CapabilityRequest,
    DataShareRequest,
    EvidenceRecorder,
    ZoneCrossingRequest,
)
from course_common import (
    AS_OF,
    SUPPORT_REVISION,
    SideEffectLedger,
    fresh_work,
    nornyx,
    prepare_support_network,
    print_decision,
)


# %% The one human approval this platform needs
def human_approval() -> ApprovalAssertion:
    return ApprovalAssertion(
        approval_ref="agentic_network_authority",
        claimed_approver_ref="human.network_owner.001",
        claimed_actor_type="human",
        role="network_governance_owner",
        granted=True,
        action_ref="external_share",
        subject_revision=SUPPORT_REVISION,
        issued_at="2026-07-17T09:00:00Z",
        expires_at="2026-07-18T09:00:00Z",
        evidence_refs=("approval_record", "agentic_network_contract_review"),
    )


def main() -> None:
    # %% Step 1 - design-time contract, controls, verified lock
    work = fresh_work("lab33")
    ledger = SideEffectLedger(work / "business_side_effects.json")
    support, contract, controls, lock, authorizer, context = prepare_support_network(work)

    print("1) DESIGN-TIME CONTRACT + LOCK VERIFIED")
    print("   contract:", contract)
    print("   controls:", controls)

    # %% Step 2 - a coordinator classifies a sanitized request
    # 2) A coordinator may classify a sanitized request.
    classify = authorizer.evaluate(
        CapabilityRequest("identity.support_coordinator", "classify_support_request"),
        context=context,
    )
    print_decision("2) classify", classify)
    assert classify.allowed

    # %% Step 3 - delegated refund proposal, with a recorded side effect
    # 3) RefundAgent receives proposal authority through the declared delegation.
    proposal = authorizer.evaluate(
        CapabilityRequest("identity.refund_agent", "propose_refund_under_limit"),
        context=context,
    )
    print_decision("3) delegated refund proposal", proposal)
    if proposal.allowed:
        ledger.record("refund_proposal_created", amount=350)

    # %% Step 4 - safe sharing allowed, token sharing denied
    # 4) Safe internal context sharing is allowed; tokens are not.
    safe_share = authorizer.evaluate(
        DataShareRequest(
            "identity.support_coordinator", "identity.policy_advisor",
            ("declared_policy",), "zone.support_internal", "zone.support_internal"
        ),
        context=context,
    )
    secret_share = authorizer.evaluate(
        DataShareRequest(
            "identity.support_coordinator", "identity.policy_advisor",
            ("tokens",), "zone.support_internal", "zone.support_internal"
        ),
        context=context,
    )
    print_decision("4a) safe internal share", safe_share)
    print_decision("4b) token share", secret_share)

    # %% Step 5 - the external crossing waits for a human
    # 5) External customer-channel crossing stops for human approval first.
    before_approval = authorizer.evaluate(
        ZoneCrossingRequest(
            "identity.refund_agent", "zone.support_internal", "zone.customer_channel"
        ),
        context=context,
    )
    print_decision("5a) external crossing without approval", before_approval)
    assert before_approval.effect.value == "approval_required"

    after_approval = authorizer.evaluate(
        ZoneCrossingRequest(
            "identity.refund_agent", "zone.support_internal", "zone.customer_channel",
            approval=human_approval(),
        ),
        context=context,
    )
    print_decision("5b) external crossing with valid human approval", after_approval)
    if after_approval.allowed:
        ledger.record("customer_response_sent", channel="customer")

    # %% Step 6 - a contract-bound evidence stream
    # 6) Record a complete, contract-bound evidence stream for one executed capability.
    recorder = EvidenceRecorder(authorizer, context, producer_id="training.capstone")
    recorder.record_decision(proposal, mission_id="GOAL-SUPPORT-001")
    if proposal.allowed:
        recorder.record_observation(
            "tool_invoked", mission_id="GOAL-SUPPORT-001",
            actor_ref="identity.refund_agent",
            capability_ref="propose_refund_under_limit",
            delegation_ref="delegation.refund_proposal",
        )
    events = work / "runtime_events.json"
    events.write_text(json.dumps(recorder.stream(), indent=2) + "\n", encoding="utf-8")
    print("6) recorder validation=", recorder.validate()["status"])

    # %% Step 7 - validate the evidence against the exact lock
    # 7) Validate the supplied evidence against the exact contract and lock.
    result = nornyx(
        "agentic-network", "evidence-validate", str(contract),
        "--events", str(events), "--lock", str(lock),
        "--as-of", AS_OF, "--strict", expected=None,
    )
    print("7) evidence-validate exit=", result.returncode)

    # %% The ledger is the whole argument
    print("BUSINESS LEDGER:")
    print(json.dumps(ledger.rows(), indent=2))
    assert ledger.count("refund_proposal_created") == 1
    assert ledger.count("customer_response_sent") == 1
    print("ANSWER: A governed system separates declaration, authorization, human approval, execution, and evidence - and proves only what each layer can actually prove.")


if __name__ == "__main__":
    main()
