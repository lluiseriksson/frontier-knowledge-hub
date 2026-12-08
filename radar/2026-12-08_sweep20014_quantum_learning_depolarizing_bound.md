# Sweep #20014 — Absence and Presence of Noise-Robust Quantum Learning Advantage (`arXiv:2612.11662`, Cycle #2007)

- **Date:** 2026-12-08
- **Paper:** *Absence and Presence of Noise-Robust Quantum Learning Advantage*, `arXiv:2612.11662` (`Quantum Learning Theory & Noisy Channels (quant-ph)`)
- **Contribution:** [#18518 — `contributions/2026-12-08_quantum_learning_depolarizing_bound/NOTE.md`](../contributions/2026-12-08_quantum_learning_depolarizing_bound/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20044` | **Verifier SHA-256:** `6485aef041135ea2dab744003d73db271985ea508c0b98c45509af7683144cc5`
- **Verification:** **CLEAN PASS** — `python -W error verify_quantum_learning_depolarizing_bound.py` -> `CHECKS=24`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QuantumLearningDepolarizingBound.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 24 exact-Q binomial channel normalizations, 2x2 depolarizing purity bounds, repetition-code nu(H)=4/3, and depth decays
- Formalized 20 Init-only Lean 4.36.0 theorems including noiseRetention_add_p, purityExcessScaled_max_depol, and globalTraceBound_monotone_bG (ALL_ZERO_BAD)
