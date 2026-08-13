from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

from nornyx.agentic import CapabilityRequest, DelegationRequest
from course_common import fresh_work, prepare_support_network, print_decision


def main() -> None:
    # %% Design-time chain
    work = fresh_work("lab20")
    _, _, _, _, authorizer, context = prepare_support_network(work)

    # %% Validate the delegation itself
    delegation = authorizer.evaluate(
        DelegationRequest("delegation.refund_proposal"), context=context
    )
    # %% The capability it grants - with its basis
    delegated_capability = authorizer.evaluate(
        CapabilityRequest("identity.refund_agent", "propose_refund_under_limit"),
        context=context,
    )
    print_decision("delegation", delegation)
    print_decision("delegated capability", delegated_capability)
    print("basis=", [(b.kind, b.ref) for b in delegated_capability.basis])
    # %% The proof
    assert delegation.allowed and delegated_capability.allowed
    assert any(b.kind == "delegation" for b in delegated_capability.basis)
    print("ANSWER: Delegation is explicit, bounded, time-scoped authority - not a role-name convention.")


if __name__ == "__main__":
    main()
