# Mark Lambert

**M.S. Information Security & Privacy (4.00 GPA) & B.S. Computer Science (3.62 GPA), The University of Texas at Austin**

I build security systems that explain access decisions, constrain AI tools, and catch unsafe code before it ships.

[LinkedIn](https://www.linkedin.com/in/mark-lambert-7121a1208/) · [ml58786@my.utexas.edu](mailto:ml58786@my.utexas.edu)

## Selected engineering work

| Project | Engineering decision | Measured result |
|---|---|---|
| [**Specter-X**](https://github.com/TexasSlammer/specter-x) · Cloud security | Batch SQLite writes around a unique event ID. Cache authorization decisions by graph version and request context. | [1,000,000 events in 145.89 s](https://github.com/TexasSlammer/specter-x/blob/main/benchmarks/results/load_test.json) at **6,854 events/s**. All [12 permission fixtures](https://github.com/TexasSlammer/specter-x/blob/main/benchmarks/results/evaluation.json) passed. |
| [**MCP Testbed**](https://github.com/TexasSlammer/mcp-testbed) · AI agent security | Separate user approval from tool output. Pin tool schemas and give a restricted worker access only to approved note snapshots. | [1,000/1,000 disallowed calls blocked](https://github.com/TexasSlammer/mcp-testbed/blob/main/benchmarks/results.json), **0/1,000 benign calls rejected**. Paired policy overhead was **34.5 µs p50** and **74.4 µs p95**. |
| [**Semgrep rule patch**](https://github.com/TexasSlammer/upstream-semgrep-contribution) · AppSec | Extended `avoid-pyyaml-load` to catch missed unsafe deserialization patterns. Filed [upstream issue #4135](https://github.com/semgrep/semgrep-rules/issues/4135). | **7 → 17** probe matches, none lost. The [six-project comparison](https://github.com/TexasSlammer/upstream-semgrep-contribution/blob/main/measurement/fp-scan-results.txt) recorded **0 new false positives across 3,578 files**. |

Specter-X and MCP measurements used Windows 11 and Python 3.12.6. The MCP benchmark repeated four disallowed and four benign fixtures 250 times each. Its timings cover policy checks and exclude worker startup and tool execution.

## Research

I’m studying how MCP servers validate request origins (CWE-346). Technical details are withheld pending coordinated disclosure.
