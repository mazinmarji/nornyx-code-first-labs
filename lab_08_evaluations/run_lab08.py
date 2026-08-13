from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

from course_common import AS_OF, fresh_work, nornyx, source_fixture


def main() -> None:
    # %% Set the stage - the canonical eval fixture
    work = fresh_work("lab08")
    support = source_fixture("examples/agentic_network_support")
    contract = support / "support_network.nyx"
    promptfoo = support / "eval/promptfoo_results.json"
    imported = work / "imported_eval_results.json"

    print("QUESTION: Is 'the model looked good' enough evidence for promotion?")
    print("WITHOUT GOVERNED EVAL: a demo can be cherry-picked and has no threshold contract.")

    # %% Import the evaluator's report and bind it to a revision
    nornyx(
        "eval-import", "promptfoo", str(promptfoo),
        "--eval-name", "support_response_quality",
        "--subject-revision", "git:feedfacefeedfacefeedfacefeedfacefeedface",
        "--out", str(imported), cwd=support,
    )
    # %% Evaluate it against the declared thresholds
    result = nornyx(
        "eval-run", str(contract), "--results", str(imported),
        "--repo", str(support), "--strict", cwd=support, expected=None,
    )
    print("WITH NORNYX: eval-run exit=", result.returncode)
    if result.stdout:
        print(result.stdout[-1200:])
    # %% The proof
    assert imported.exists()
    print("ANSWER: Promotion should be based on declared metrics, dataset integrity, and evidence.")


if __name__ == "__main__":
    main()
