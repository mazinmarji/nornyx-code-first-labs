from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

import yaml
from nornyx.agentic import DelegationRequest, EvaluationContext, load_authorizer
from course_common import AS_OF, SUPPORT_REVISION, copy_support_fixture, fresh_work, nornyx, print_decision


def main() -> None:
    # %% Copy the canonical contract
    work = fresh_work("lab23")
    support = copy_support_fixture(work)
    contract = support / "support_network.nyx"

    # %% Amend it - revoke, and retire what asserted the authority
    doc = yaml.safe_load(contract.read_text(encoding="utf-8"))
    network = doc["agentic_network"]

    # 1) Declare the revocation. Every governed object carries its own id, so a
    #    revocation is a first-class contract entry, not a flag on something else.
    #    (The id guard makes this edit idempotent - governance edits should be
    #    safe to apply twice, and it lets a notebook cell re-run cleanly.)
    revocation_id = "revocation.refund_proposal_withdrawn"
    if not any(r.get("id") == revocation_id for r in network["revocations"]):
        network["revocations"].append({
            "id": revocation_id,
            "target": {"kind": "delegation", "delegation_ref": "delegation.refund_proposal"},
            "effective_at": "2026-07-17T09:30:00Z",
            "reason": "Training revocation after authority review.",
            "required_approval_refs": ["agentic_network_authority"],
            "required_evidence_refs": ["agentic_network_contract_review"],
        })

    # 2) A revocation is not the whole story. The contract must stay internally
    #    consistent, and Nornyx refuses to generate controls until it is:
    #      AN_DELEGATION_REVOKED      - a delegation cannot still claim status active
    #      AN_RELATION_CONTRADICTORY  - a delegates_to relation cannot assert a
    #                                   delegation that has been revoked
    #    Withdrawing authority means retiring everything that asserted it.
    for delegation in network["delegations"]:
        if delegation["id"] == "delegation.refund_proposal":
            delegation["status"] = "revoked"
    network["relations"] = [
        relation for relation in network["relations"]
        if relation.get("delegation_ref") != "delegation.refund_proposal"
    ]

    contract.write_text(yaml.safe_dump(doc, sort_keys=False), encoding="utf-8")

    # %% Regenerate, re-lock, re-evaluate
    generated = work / "controls"; lock = work / "lock.json"
    nornyx("agentic-network", "generate", str(contract), "--out", str(generated),
           "--as-of", AS_OF, cwd=support)
    nornyx("agentic-network", "lock", str(contract), "--artifacts", str(generated),
           "--out", str(lock), "--as-of", AS_OF, cwd=support)
    authorizer = load_authorizer(str(contract), str(lock), validation_as_of=AS_OF)
    context = EvaluationContext(decision_at=AS_OF, observed_subject_revision=SUPPORT_REVISION)
    decision = authorizer.evaluate(DelegationRequest("delegation.refund_proposal"), context=context)
    print_decision("revoked delegation", decision)
    # %% The proof
    assert decision.code.value == "DELEGATION_INACTIVE"
    print("ANSWER: Authority can be valid yesterday and invalid today; decision_at is part of governance semantics.")


if __name__ == "__main__":
    main()
