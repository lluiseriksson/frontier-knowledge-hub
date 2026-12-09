# Towards Multidimensional Span-Level Summarization Evaluation (`arXiv:2612.10210`)

- **Cycle:** `#2653` | **Contrib:** `#21888` | **Sweep:** `#24219`
- **Opportunity ID:** `OPP-2026-12-09-24124`
- **Domain:** `Computation and Language, Span Summarization Evaluation (cs.CL)`
- **Python Verifier (`-W error`):** [`verify_multidimensional_span_f1_agreement.py`](./verify_multidimensional_span_f1_agreement.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=64cb68e56d47d4389a2213ee5e3f409283a01bd6b2172e8ff5aab745d4312efb`
- **Lean 4.36.0 Module:** [`lean/MultidimensionalSpanF1Agreement.lean`](./lean/MultidimensionalSpanF1Agreement.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies SEMA_lambda harmonic F1 closed form 2*(A+eps)/(||H||+||G||+2*eps) in [0, 1], soft agreement bounds, and MBR utility bounds.

- Verified 3 exact-Q SEMA_lambda harmonic identity, full-agreement unity saturation, and faithfulness error-score domination checks
- Formalized 20 Init-only Lean 4.36.0 theorems including sema_harmonic_cross_identity, sema_unit_upper_bound, and faith_score_ge_total_score (ALL_ZERO_BAD)
