# Sweep #24219 — Towards Multidimensional Span-Level Summarization Evaluation (`arXiv:2612.10210`, Cycle #2653)

- **Date:** 2026-12-09
- **Paper:** *Towards Multidimensional Span-Level Summarization Evaluation*, `arXiv:2612.10210` (`Computation and Language, Span Summarization Evaluation (cs.CL)`)
- **Contribution:** [#21888 — `contributions/2026-12-09_multidimensional_span_f1_agreement/NOTE.md`](../contributions/2026-12-09_multidimensional_span_f1_agreement/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24124` | **Verifier SHA-256:** `64cb68e56d47d4389a2213ee5e3f409283a01bd6b2172e8ff5aab745d4312efb`
- **Verification:** **CLEAN PASS** — `python -W error verify_multidimensional_span_f1_agreement.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MultidimensionalSpanF1Agreement.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q SEMA_lambda harmonic identity, full-agreement unity saturation, and faithfulness error-score domination checks
- Formalized 20 Init-only Lean 4.36.0 theorems including sema_harmonic_cross_identity, sema_unit_upper_bound, and faith_score_ge_total_score (ALL_ZERO_BAD)
