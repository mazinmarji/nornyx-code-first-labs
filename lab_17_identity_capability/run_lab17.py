from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

from nornyx.agentic import CapabilityRequest
from course_common import fresh_work, prepare_support_network, print_decision


def main() -> None:
    # %% Design-time chain - generate, lock, verify, load
    work = fresh_work("lab17")
    _, _, _, _, authorizer, context = prepare_support_network(work)

    # %% Same capability, two identities
    print("WITHOUT GOVERNANCE: a string role name does not prove authority.")
    allowed = authorizer.evaluate(
        CapabilityRequest("identity.refund_agent", "propose_refund_under_limit"),
        context=context,
    )
    denied = authorizer.evaluate(
        CapabilityRequest("identity.policy_advisor", "propose_refund_under_limit"),
        context=context,
    )
    print_decision("refund agent via bounded delegation", allowed)
    print_decision("policy advisor requesting refund proposal", denied)
    # %% The proof
    assert allowed.allowed and not denied.allowed
    print("ANSWER: Identity and capability are separate declarations; authority is evaluated from contract state.")


if __name__ == "__main__":
    main()
