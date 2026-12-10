# CHASE: Conformal Heuristic Search for Multi-hop Evidence Retrieval on Knowledge Graphs (`arXiv:2612.09862`)

- **Cycle:** `#2803` | **Contrib:** `#23193` | **Sweep:** `#25704`
- **Opportunity ID:** `OPP-2026-12-10-25609`
- **Domain:** `Conformal Prediction & Graph Search, Multi-Hop Evidence Retrieval (cs.AI, cs.IR)`
- **Python Verifier (`-W error`):** [`verify_chase_conformal.py`](./verify_chase_conformal.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5776d90a0ce98c38e28a8602a0f3a15f0937185270afcfa440316af4c39cdf6c`
- **Lean 4.36.0 Module:** [`lean/CHASEConformalSearch.lean`](./lean/CHASEConformalSearch.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact 3-hop Bellman-Ford DP nestedness (sigma*=6/5), binomial tail P(N)=761/9765625 (bounds [78116629/107421875, 4/5]), and ceiling r_C=3/4 <= rho_H=1.

- Verified 3 exact-Q suites covering H-hop min-plus DP threshold equivalence, exact split-conformal coverage bounds, and retrieve-then-filter ceiling dominance
- Formalized 20 Init-only Lean 4.36.0 theorems including dp_relax_nonneg, conformal_coverage_sandwich, and dp_complexity_bound (ALL_ZERO_BAD)
