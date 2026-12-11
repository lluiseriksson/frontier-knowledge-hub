# Sweep #30873 — Axiom@mReDDIT2026: A Cost-Sensitive Learning Approach to Multilingual Regret Detection and Domain Identification (`arXiv:2612.17253`, Cycle #3522)

- **Date:** 2026-12-11
- **Paper:** *Axiom@mReDDIT2026: A Cost-Sensitive Learning Approach to Multilingual Regret Detection and Domain Identification*, `arXiv:2612.17253` (`Artificial Intelligence (cs.AI); Computation and Language (cs.CL)`)
- **Contribution:** [#27637 — `contributions/2026-12-11_axiom_cost_sensitive_regret/NOTE.md`](../contributions/2026-12-11_axiom_cost_sensitive_regret/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30333` | **Verifier SHA-256:** `ac8bdb93c33073d3381e79b578f575515fb33c1e23c0fd300e45b6aaa98e8943`
- **Verification:** **CLEAN PASS** — `python -W error verify_axiom_cost_sensitive_regret.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AxiomCostSensitiveRegret.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q cost-sensitive NLP suites confirming 0.8335/0.5591 mReDDIT benchmarks, inverse-frequency class balance, and Macro-F1 bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including macro_f1_bounded_by_max, imbalance_majority_exceeds_minorities, and english_macro_f1_exceeds_tulu (ALL_ZERO_BAD)
