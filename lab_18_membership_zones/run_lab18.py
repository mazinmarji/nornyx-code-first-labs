from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

from nornyx.agentic import ZoneCrossingRequest
from course_common import fresh_work, prepare_support_network, print_decision


def main() -> None:
    # %% Design-time chain
    work = fresh_work("lab18")
    _, _, _, _, authorizer, context = prepare_support_network(work)

    # %% A declared external crossing
    crossing = authorizer.evaluate(
        ZoneCrossingRequest(
            "identity.refund_agent", "zone.support_internal", "zone.customer_channel"
        ),
        context=context,
    )
    # %% A crossing from a zone with no membership
    wrong_source = authorizer.evaluate(
        ZoneCrossingRequest(
            "identity.refund_agent", "zone.customer_channel", "zone.support_internal"
        ),
        context=context,
    )
    print_decision("declared external crossing without approval", crossing)
    print_decision("crossing from a zone with no membership", wrong_source)
    # %% The proof
    assert crossing.effect.value == "approval_required"
    assert not wrong_source.allowed
    print("ANSWER: A zone name is not authority; valid membership and a declared transition are required.")


if __name__ == "__main__":
    main()
