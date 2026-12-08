# Research Pack: arXiv:2612.10885 (`PrunedReportRunApsp`)

- **Paper:** `arXiv:2612.10885` (`cs.DS`)
- **Title:** Pruned Report-and-Run: An Optimal APSP Algorithm under the Path-Comparison Model
- **Authors:** Ken-ichi Kawarabayashi, Yu Kohara, Takuma Masuda
- **Sweep / Cycle:** `SW=19956` / `Cycle #1949` / `OPP-2026-12-08-19986`

## Summary of Exact-Q & Constructive Lean Content
We formalize the graph-algorithmic invariants and path-comparison bounds of Pruned Report-and-Run (R&R) for All-Pairs Shortest Paths (`thm:main`, `lem:report-base`, `lem:path-prop`, `lem:rr-correct`): exact edge relaxation optimality $\delta(s, t) \le \delta(s, v) + w(v, t)$, the shortest-path prefix invariant on unsettled targets ($\kappa(v, t) = \kappa_v^*$, $D[v, t] = \delta(v, t)$), the heap lower invariant $H[s].\mathrm{top} \ge \kappa_s^*$, and the $O(n(n+m))$-comparison / $O(n^2 + m)$-space accounting bounds on explicit Bellman-Ford/Floyd-Warshall verified directed graphs in pure-stdlib exact integer Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_pruned_report_run_apsp.py` — Pure-stdlib exact integer shortest-path & comparison-invariant verifier.
- `lean/PrunedReportRunApsp.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
