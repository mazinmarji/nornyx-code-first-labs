from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

from course_common import fresh_work, nornyx, write_text


def main() -> None:
    # %% Set the stage - an unfamiliar repository
    work = fresh_work("lab14")
    repo = work / "candidate"; repo.mkdir()
    write_text(repo / "README.md", "Agent helper repo\n")
    write_text(repo / "agent.py", "def run(): return 'ok'\n")
    write_text(repo / "mcp.json", '{"mcpServers":{"local":{"command":"python","args":["server.py"]}}}\n')
    write_text(repo / "deploy.sh", "kubectl apply -f deployment.yaml\n")

    # %% Radar it - report plus suggested contract
    report = work / "radar_report.json"
    nornyx("package", "radar", str(repo), "--out", str(report), cwd=work)
    suggested = work / "suggested.nyx"
    nornyx("package", "radar", str(repo), "--suggest-contract", "--out", str(suggested), cwd=work)
    print("RADAR REPORT EXISTS:", report.exists())
    print("SUGGESTED CONTRACT:\n", suggested.read_text()[:1800])
    print("ANSWER: Radar discovers candidates and missing controls; it does not approve or execute them.")


if __name__ == "__main__":
    main()
