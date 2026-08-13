from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

from course_common import AS_OF, copy_support_fixture, fresh_work, nornyx


def main() -> None:
    # %% Set the stage
    work = fresh_work("lab24")
    support = copy_support_fixture(work)
    contract = support / "support_network.nyx"
    controls = work / "controls"; lock = work / "network.lock"

    # %% Generate, lock, verify - the design-time chain
    # --as-of pins governance validation to the course's decision time. Without
    # it, `check` evaluates the fixture's dated approvals and evidence against
    # today and reports them as expired - which is correct behaviour, and the
    # reason every dated command in this course carries the same timestamp.
    nornyx("check", str(contract), "--as-of", AS_OF, cwd=support)
    nornyx("agentic-network", "generate", str(contract), "--out", str(controls),
           "--as-of", AS_OF, cwd=support)
    nornyx("agentic-network", "lock", str(contract), "--artifacts", str(controls),
           "--out", str(lock), "--as-of", AS_OF, cwd=support)
    nornyx("agentic-network", "lock-check", str(contract), "--lock", str(lock),
           "--artifacts", str(controls), "--as-of", AS_OF, cwd=support)
    print("ORIGINAL CONTRACT/ARTIFACT/LOCK: PASS")

    # %% Drift the contract by one descriptive phrase
    text = contract.read_text(encoding="utf-8")
    contract.write_text(text.replace(
        "bounded customer-support agent network",
        "bounded customer-support agent network with a drift edit",
        1,
    ), encoding="utf-8")
    stale = nornyx("agentic-network", "lock-check", str(contract), "--lock", str(lock),
                   "--artifacts", str(controls), "--as-of", AS_OF,
                   cwd=support, expected=None)
    print("AFTER CONTRACT DRIFT exit=", stale.returncode)
    # %% The proof
    assert stale.returncode != 0
    print("ANSWER: The lock binds the exact contract revision and deterministic controls; it does not prove runtime truth.")


if __name__ == "__main__":
    main()
