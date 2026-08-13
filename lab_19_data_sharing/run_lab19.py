from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

from nornyx.agentic import DataShareRequest
from course_common import fresh_work, prepare_support_network, print_decision


def main() -> None:
    # %% Design-time chain
    work = fresh_work("lab19")
    _, _, _, _, authorizer, context = prepare_support_network(work)

    # %% An allowlisted category
    safe = authorizer.evaluate(
        DataShareRequest(
            identity_ref="identity.support_coordinator",
            target_ref="identity.policy_advisor",
            categories=("declared_policy",),
            source_zone="zone.support_internal",
            target_zone="zone.support_internal",
        ),
        context=context,
    )
    # %% A sensitive category
    sensitive = authorizer.evaluate(
        DataShareRequest(
            identity_ref="identity.support_coordinator",
            target_ref="identity.policy_advisor",
            categories=("tokens",),
            source_zone="zone.support_internal",
            target_zone="zone.support_internal",
        ),
        context=context,
    )
    print_decision("allowlisted category", safe)
    print_decision("sensitive token category", sensitive)
    # %% The proof
    assert safe.allowed and sensitive.code.value == "SENSITIVE_SHARING"
    print("ANSWER: Sharing is a governed action; four sensitive categories are never shareable.")


if __name__ == "__main__":
    main()
