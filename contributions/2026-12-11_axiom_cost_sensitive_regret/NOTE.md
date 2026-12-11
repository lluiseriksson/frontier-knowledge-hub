# Axiom@mReDDIT2026: A Cost-Sensitive Learning Approach to Multilingual Regret Detection and Domain Identification (`arXiv:2612.17253`)

- **Cycle:** `#3522` | **Contrib:** `#27637` | **Sweep:** `#30873`
- **Opportunity ID:** `OPP-2026-12-11-30333`
- **Domain:** `Artificial Intelligence (cs.AI); Computation and Language (cs.CL)`
- **Python Verifier (`-W error`):** [`verify_axiom_cost_sensitive_regret.py`](./verify_axiom_cost_sensitive_regret.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ac8bdb93c33073d3381e79b578f575515fb33c1e23c0fd300e45b6aaa98e8943`
- **Lean 4.36.0 Module:** [`AxiomCostSensitiveRegret.lean`](./AxiomCostSensitiveRegret.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies HASOC 2026 mReDDIT benchmark metrics (3rd place English Macro-F1 = 0.8335, 7th place Tulu Macro-F1 = 0.5591; +0.2744 gap), inverse-frequency cost-sensitive weighting conservation w_c * N_c = N_tot / 3 across Action/Inaction/No-Regret, and Macro-F1 averaging.

- Verified 3 exact-Q cost-sensitive NLP suites confirming 0.8335/0.5591 mReDDIT benchmarks, inverse-frequency class balance, and Macro-F1 bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including macro_f1_bounded_by_max, imbalance_majority_exceeds_minorities, and english_macro_f1_exceeds_tulu (ALL_ZERO_BAD)
