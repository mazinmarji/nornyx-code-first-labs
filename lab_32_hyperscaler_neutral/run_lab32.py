from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

from dataclasses import dataclass
from typing import Callable
from nornyx.agentic import CapabilityRequest
from nornyx.agentic.authzen import capability_request_to_authzen, evaluate_authzen_capability
from course_common import SideEffectLedger, fresh_work, prepare_support_network


# %% A complete PEP in eleven lines
@dataclass
class PortablePEP:
    """Example PEP: enforcement remains outside Nornyx Core."""
    evaluate: Callable[[dict], dict]

    def enforce(self, request: dict, action: Callable[[], str]) -> str:
        decision = self.evaluate(request)
        if decision.get("decision") is not True:
            raise PermissionError("PEP denied the action")
        return action()


def main() -> None:
    # %% Set the stage
    work = fresh_work("lab32")
    ledger = SideEffectLedger(work / "effects.json")
    _, _, _, _, authorizer, context = prepare_support_network(work)

    def action():
        ledger.record("portable_action")
        return "done"

    # Nornyx determines meaning locally. AuthZEN carries the exchange. This
    # training PEP performs enforcement. A cloud gateway could occupy the same PEP role.
    # %% An allowed portable request executes exactly once
    pep = PortablePEP(lambda payload: evaluate_authzen_capability(authorizer, payload))
    request = capability_request_to_authzen(
        CapabilityRequest("identity.policy_advisor", "retrieve_declared_policy"),
        context=context,
    )
    print("PEP RESULT:", pep.enforce(request, action))
    print("executions=", ledger.count("portable_action"))
    assert ledger.count("portable_action") == 1

    # %% A denied request never reaches the callable
    denied_request = capability_request_to_authzen(
        CapabilityRequest("identity.policy_advisor", "propose_refund_under_limit"),
        context=context,
    )
    try:
        pep.enforce(denied_request, action)
    except PermissionError:
        print("DENIED PORTABLE EXCHANGE: business action did not run again")
    assert ledger.count("portable_action") == 1
    print("ANSWER: Keep Nornyx vendor-neutral: governance meaning in Nornyx, standard exchange at the boundary, enforcement in the chosen PEP/runtime.")


if __name__ == "__main__":
    main()
