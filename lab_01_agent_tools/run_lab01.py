from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

from course_common import SideEffectLedger, fresh_work


# %% Two designs for the same intent
def issue_refund(ledger: SideEffectLedger, amount: int) -> str:
    ledger.record("refund_executed", amount=amount)
    return f"refund-{amount}"


def propose_refund(amount: int) -> dict[str, object]:
    return {"proposed_amount": amount, "requires_execution_authority": True}


def main() -> None:
    # %% Set the stage - one ledger per design, so both can be compared at the end
    work = fresh_work("lab01")
    plain_ledger = SideEffectLedger(work / "side_effects.json")
    governed_ledger = SideEffectLedger(work / "side_effects_governed.json")

    # Variant A: a tool-using agent receives the consequential function directly.
    # %% Variant A - the agent holds the consequential callable
    result = issue_refund(plain_ledger, 900)
    print("WITHOUT GOVERNANCE:", result, "executions=", plain_ledger.count("refund_executed"))

    # Variant B at this beginner stage: split proposal from execution before
    # adding Nornyx runtime authorization in later labs.
    # %% Variant B - propose, do not execute
    proposal = propose_refund(900)
    print("BOUNDED DESIGN:", proposal, "executions=", governed_ledger.count("refund_executed"))

    # %% The proof
    assert plain_ledger.count("refund_executed") == 1
    assert governed_ledger.count("refund_executed") == 0
    print("ANSWER: A useful AI agent becomes consequential when a callable can change state.")


if __name__ == "__main__":
    main()
