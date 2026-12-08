# EgoIDK: Benchmarking Abstention under Missing Visual Evidence in Egocentric Videos (`arXiv:2612.11598`)

- **Cycle:** `#2067` | **Contrib:** `#18578` | **Sweep:** `#20074`
- **Opportunity ID:** `OPP-2026-12-08-20104`
- **Domain:** `Egocentric Video Abstention & Harmonic Evaluation (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_egoidk_abstention_harmonic_bounds.py`](./verify_egoidk_abstention_harmonic_bounds.py) — `CHECKS=6`, `OVERALL: ALL PASS`, `CERT_SHA256=fdcc14c75a5af0a4f1a04e6de73a1f36976ee423e42e548e0e1b0b117b334aa2`
- **Lean 4.36.0 Module:** [`lean/EgoidkAbstentionHarmonicBounds.lean`](./lean/EgoidkAbstentionHarmonicBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Youden abstention separation Delta = Abst_U - Abst_A in [-1, 1], Cov_A = 1 - Abst_A conservation, and HM <= AM overall score bound.

- Verified 6 exact-Q policy evaluations showing Delta=0 for input-independent abstainers and HM=0 degeneration guard
- Formalized 20 Init-only Lean 4.36.0 theorems including youdenDelta_upper, covRate_sum_eq, and amGapNum_zero_diag (ALL_ZERO_BAD)
