# Sweep #25704 — CHASE: Conformal Heuristic Search for Multi-hop Evidence Retrieval on Knowledge Graphs (`arXiv:2612.09862`, Cycle #2803)

- **Date:** 2026-12-10
- **Paper:** *CHASE: Conformal Heuristic Search for Multi-hop Evidence Retrieval on Knowledge Graphs*, `arXiv:2612.09862` (`Conformal Prediction & Graph Search, Multi-Hop Evidence Retrieval (cs.AI, cs.IR)`)
- **Contribution:** [#23193 — `contributions/2026-12-10_chase_conformal_kg_search/NOTE.md`](../contributions/2026-12-10_chase_conformal_kg_search/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25609` | **Verifier SHA-256:** `5776d90a0ce98c38e28a8602a0f3a15f0937185270afcfa440316af4c39cdf6c`
- **Verification:** **CLEAN PASS** — `python -W error verify_chase_conformal.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CHASEConformalSearch.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering H-hop min-plus DP threshold equivalence, exact split-conformal coverage bounds, and retrieve-then-filter ceiling dominance
- Formalized 20 Init-only Lean 4.36.0 theorems including dp_relax_nonneg, conformal_coverage_sandwich, and dp_complexity_bound (ALL_ZERO_BAD)
