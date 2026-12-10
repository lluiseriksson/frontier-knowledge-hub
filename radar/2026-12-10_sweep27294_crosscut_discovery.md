# Sweep #27294 — Crosscut Model for Discovery and Insight (`arXiv:2612.09146`, Cycle #3058)

- **Date:** 2026-12-10
- **Paper:** *Crosscut Model for Discovery and Insight*, `arXiv:2612.09146` (`Artificial Intelligence & Discrete Mathematics (cs.AI; cs.DM; cs.SI)`)
- **Contribution:** [#24573 — `contributions/2026-12-10_crosscut_discovery/NOTE.md`](../contributions/2026-12-10_crosscut_discovery/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27199` | **Verifier SHA-256:** `a82e0102d91d152fd48ea1a7f514b8cbd7b303a5f75067314c66656f35a84ff7`
- **Verification:** **CLEAN PASS** — `python -W error verify_crosscut_discovery.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CrosscutDiscovery.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q graph-distance and regression-variance suites over shortest-path matrices confirming span gain equality and nonnegative cross/within split
- Formalized 20 Init-only Lean 4.36.0 theorems including span_diff_factorization, span_term_nonneg, and regression_weight_le_one_num (ALL_ZERO_BAD)
