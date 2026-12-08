# Sweep #18679 — Exact Erdos-Kleitman Non-Uniform Matching Extremal Families (`arXiv:2612.09792`, Cycle #1562)

- **Date:** 2026-12-08
- **Paper:** *Solution of the Erdos--Kleitman matching problem for large matchings*, `arXiv:2612.09792` (`Extremal Combinatorics / Hypergraph Matchings (math.CO)`)
- **Contribution:** [#17412 — `contributions/2026-12-08_erdos_kleitman_large_matchings/NOTE.md`](../contributions/2026-12-08_erdos_kleitman_large_matchings/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18709` | **Lemma ID:** `LEM-2026-12-08-333316921`
- **Verification:** **CLEAN PASS** — python -W error verify_erdos_kleitman_large_matchings.py -> CHECKS=2846/2846, OVERALL: ALL PASS; lean -DwarningAsError=true ErdosKleitmanLargeMatchings.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `4b6cd3c5b839ab0d660c58df9986b84a945ce8999651de64e18edb8b06010c14`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact rational two-valued vertex weight verification proving sum w(v) = s - 1/(m(k+1)) < s for H^k and s - 1/(m+1) < s for P so nu(F) < s unconditionally
Exhaustive subset-DFS matching checks and exact Pascal binomial counts across all m+2 extremal candidates (H^0..H^m, P) and Kleitman e(ms,s)=2e(ms-1,s) doubling
Exact verification of cyclic partition Lemma 2.2 inequality I_{b+1} >= h*I_b enabling sublinear transition bounds between H^k and H^{k+1}
