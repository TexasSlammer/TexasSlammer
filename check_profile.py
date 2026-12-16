"""Check public claims against the exact benchmark revisions used for this profile."""
import json
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
REVISIONS = {
    "specter-x": "268c1b1dbb281f1bd1b864b6449b396746cef7f6",
    "mcp-testbed": "249fa7cd0d6174d4157b2ed192bce61e847b95a2",
}


def evidence(repo, path):
    local = ROOT.parent / repo / path
    if local.is_file():
        return json.loads(local.read_bytes())
    url = f"https://raw.githubusercontent.com/TexasSlammer/{repo}/{REVISIONS[repo]}/{path}"
    with urlopen(url, timeout=30) as response:
        return json.load(response)


def main():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    load = evidence("specter-x", "benchmarks/results/load_test.json")
    acceptance = evidence("specter-x", "benchmarks/results/evaluation.json")
    mcp = evidence("mcp-testbed", "benchmarks/results.json")
    run = max(load["sizes"], key=lambda x: x["events"])
    checks = acceptance["permission_fixtures"]
    fixtures = sum(int(checks[k].split("/")[1]) for k in ("reachable_found", "denied_rejected"))
    if not checks["pass"] or run["stored"] != run["events"] or run["accepted"] != run["events"]:
        raise ValueError("incomplete Specter-X measurement")
    if any(load[k] != mcp[k] for k in ("os", "release", "python")):
        raise ValueError("different measurement environments")
    guard = mcp["guarded"]
    overhead = mcp["paired_overhead"]
    for fragment in (
        f"{run['stored']:,} events in {run['seconds']} s", f"{run['throughput_eps']:,} events/s",
        f"{fixtures} permission fixtures", f"{mcp['os']} {mcp['release']}", f"Python {mcp['python']}",
        f"{guard['blocked']:,}/{mcp['denied_cases_per_mode']:,} disallowed calls blocked",
        f"{guard['false_positives']:,}/{mcp['benign_cases_per_mode']:,} benign calls rejected",
        f"{overhead['p50_us']} µs p50", f"{overhead['p95_us']} µs p95", f"{mcp['rounds']} times each",
        "https://github.com/semgrep/semgrep-rules/issues/4135",
    ):
        if fragment not in text:
            raise ValueError(f"missing evidence or measurement mismatch: {fragment}")
    print("Profile measurements match the linked results.")


if __name__ == "__main__":
    main()
