from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

from course_common import fresh_work, nornyx, write_text

# %% A member-repo template
MEMBER = """
nornyx: "0.1"
project: {name: %s}
policies:
  - name: SafeDeliveryPolicy
    rules:
%s
"""


def main() -> None:
    # %% Set the stage - two services, one diverges
    work = fresh_work("lab11")
    a = work / "service-a"; b = work / "service-b"
    a.mkdir(); b.mkdir()
    canonical = [
        "      - deny secrets_to_llm",
        "      - require tests_if_code_changed",
        "      - require human_approval_before_merge",
    ]
    divergent = canonical[:-1]
    write_text(a / "nornyx.nyx", MEMBER % ("ServiceA", "\n".join(canonical)))
    write_text(b / "nornyx.nyx", MEMBER % ("ServiceB", "\n".join(divergent)))
    manifest = write_text(work / "nornyx.workspace.yaml", """
workspace: AcmeOrg
policies:
  SafeDeliveryPolicy:
    - deny secrets_to_llm
    - require tests_if_code_changed
    - require human_approval_before_merge
members:
  - path: service-a/nornyx.nyx
  - path: service-b/nornyx.nyx
""")
    # %% Check divergence
    before = nornyx("workspace-check", "--manifest", str(manifest), cwd=work, expected=None)
    print("BEFORE SYNC exit=", before.returncode)
    assert before.returncode != 0
    # %% Propagate the canonical policy
    nornyx("workspace-check", "--manifest", str(manifest), "--write", cwd=work)
    after = nornyx("workspace-check", "--manifest", str(manifest), cwd=work, expected=None)
    print("AFTER SYNC exit=", after.returncode)
    # %% The proof
    assert after.returncode == 0
    print("ANSWER: Put org policy above repos, check divergence, and propagate through reviewable changes.")


if __name__ == "__main__":
    main()
