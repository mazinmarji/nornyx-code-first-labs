from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

from nornyx.agentic import ApprovalAssertion, ApprovalRequest, ZoneCrossingRequest
from course_common import SUPPORT_REVISION, fresh_work, prepare_support_network, print_decision


# %% An approval assertion is a composite claim
def approval(
    actor_type: str = "human",
    role: str = "network_governance_owner",
    action_ref: str = "approve_agentic_network_contract",
):
    # An approval is scoped to one action. A bare ApprovalRequest is checked
    # against the requirement's own action scope; inside a zone crossing it is
    # checked against the gate's action classes instead. Supplying the wrong
    # action_ref is rejected with APPROVAL_ACTION_MISMATCH before anything else
    # about the approver is even considered.
    return ApprovalAssertion(
        approval_ref="agentic_network_authority",
        claimed_approver_ref="human.operator.001" if actor_type == "human" else "ai.approver",
        claimed_actor_type=actor_type,
        role=role,
        granted=True,
        action_ref=action_ref,
        subject_revision=SUPPORT_REVISION,
        issued_at="2026-07-17T09:00:00Z",
        expires_at="2026-07-18T09:00:00Z",
        evidence_refs=("approval_record", "agentic_network_contract_review"),
    )


def main() -> None:
    # %% Design-time chain
    work = fresh_work("lab22")
    _, _, _, _, authorizer, context = prepare_support_network(work)

    # %% An AI cannot approve
    ai_approval = authorizer.evaluate(
        ApprovalRequest("identity.refund_agent", approval("ai_tool")), context=context
    )
    # %% A valid human approval
    human_approval = authorizer.evaluate(
        ApprovalRequest("identity.refund_agent", approval()), context=context
    )
    # %% The approval unlocks the crossing
    crossing = authorizer.evaluate(
        ZoneCrossingRequest(
            "identity.refund_agent", "zone.support_internal", "zone.customer_channel",
            approval=approval(action_ref="external_share"),
        ),
        context=context,
    )
    print_decision("AI-generated approval", ai_approval)
    print_decision("valid human approval", human_approval)
    print_decision("external crossing with that approval", crossing)
    # %% The proof
    assert ai_approval.code.value == "APPROVAL_NON_HUMAN"
    assert human_approval.allowed and crossing.allowed
    print("ANSWER: A valid approval binds human role, action, evidence, revision, and time.")


if __name__ == "__main__":
    main()
