# Sweep #20074 — EgoIDK: Benchmarking Abstention under Missing Visual Evidence in Egocentric Videos (`arXiv:2612.11598`, Cycle #2067)

- **Date:** 2026-12-08
- **Paper:** *EgoIDK: Benchmarking Abstention under Missing Visual Evidence in Egocentric Videos*, `arXiv:2612.11598` (`Egocentric Video Abstention & Harmonic Evaluation (cs.CV)`)
- **Contribution:** [#18578 — `contributions/2026-12-08_egoidk_abstention_harmonic_bounds/NOTE.md`](../contributions/2026-12-08_egoidk_abstention_harmonic_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20104` | **Verifier SHA-256:** `fdcc14c75a5af0a4f1a04e6de73a1f36976ee423e42e548e0e1b0b117b334aa2`
- **Verification:** **CLEAN PASS** — `python -W error verify_egoidk_abstention_harmonic_bounds.py` -> `CHECKS=6`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EgoidkAbstentionHarmonicBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 6 exact-Q policy evaluations showing Delta=0 for input-independent abstainers and HM=0 degeneration guard
- Formalized 20 Init-only Lean 4.36.0 theorems including youdenDelta_upper, covRate_sum_eq, and amGapNum_zero_diag (ALL_ZERO_BAD)
