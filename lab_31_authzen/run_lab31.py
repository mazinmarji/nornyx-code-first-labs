from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

import json
from nornyx.agentic import CapabilityRequest
from nornyx.agentic.authzen import (
    capability_request_to_authzen,
    evaluate_authzen_capability,
)
from course_common import fresh_work, prepare_support_network


# %% What lock-in looks like
def provider_specific_request(identity: str, capability: str) -> dict:
    return {"principal": identity, "permission": capability, "vendor": "example-cloud"}


def main() -> None:
    # %% Design-time chain
    work = fresh_work("lab31")
    _, _, _, _, authorizer, context = prepare_support_network(work)

    # %% Variant A - a vendor-specific shape
    print("WITHOUT INTEROPERABILITY:")
    print(json.dumps(provider_specific_request(
        "identity.policy_advisor", "retrieve_declared_policy"), indent=2))

    # %% Variant B - the AuthZEN round trip
    request = CapabilityRequest(
        "identity.policy_advisor", "retrieve_declared_policy"
    )
    authzen_request = capability_request_to_authzen(request, context=context)
    authzen_decision = evaluate_authzen_capability(authorizer, authzen_request)
    print("AUTHZEN REQUEST:\n", json.dumps(authzen_request, indent=2))
    print("AUTHZEN DECISION:\n", json.dumps(authzen_decision, indent=2))
    # %% The proof
    assert authzen_decision["decision"] is True
    print("ANSWER: Nornyx can preserve its governance meaning while exchanging a standard AuthZEN 1.0 authorization shape.")


if __name__ == "__main__":
    main()
