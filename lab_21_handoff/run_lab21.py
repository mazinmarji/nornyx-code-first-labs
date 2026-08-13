from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

from nornyx.agentic import CapabilityRequest, HandoffRequest
from course_common import fresh_work, prepare_support_network, print_decision


def main() -> None:
    # %% Design-time chain
    work = fresh_work("lab21")
    _, _, _, _, authorizer, context = prepare_support_network(work)

    # %% The declared handoff
    handoff = authorizer.evaluate(
        HandoffRequest("handoff.high_value_escalation"), context=context
    )
    # %% The target holds its own authority
    escalation_agent = authorizer.evaluate(
        CapabilityRequest("identity.escalation_agent", "escalate_high_value_refund"),
        context=context,
    )
    # %% No authority rubs off on anyone else
    refund_agent = authorizer.evaluate(
        CapabilityRequest("identity.refund_agent", "escalate_high_value_refund"),
        context=context,
    )
    print_decision("declared handoff", handoff)
    print_decision("target already holds required authority", escalation_agent)
    print_decision("other agent does not gain authority", refund_agent)
    # %% The proof
    assert handoff.allowed and escalation_agent.allowed and not refund_agent.allowed
    print("ANSWER: Handoff transfers responsibility; the target must independently hold the required capability.")


if __name__ == "__main__":
    main()
