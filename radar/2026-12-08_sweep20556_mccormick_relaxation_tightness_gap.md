# Sweep #20556 — Relaxation-Aware Artificial Neural Network Training for Deterministic Global Optimization (`arXiv:2612.11610`, Cycle #2104)

- **Date:** 2026-12-08
- **Paper:** *Relaxation-Aware Artificial Neural Network Training for Deterministic Global Optimization*, `arXiv:2612.11610` (`Deterministic Global Optimization & McCormick Envelopes (math.OC)`)
- **Contribution:** [#18770 — `contributions/2026-12-08_mccormick_relaxation_tightness_gap/NOTE.md`](../contributions/2026-12-08_mccormick_relaxation_tightness_gap/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20586` | **Verifier SHA-256:** `b1c783a92824889da9146411b702e76f9f2f1fc2eb1538bf81b710eb4709a467`
- **Verification:** **CLEAN PASS** — `python -W error verify_mccormick_relaxation_tightness_gap.py` -> `CHECKS=17`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MccormickRelaxationTightnessGap.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 17 exact-Q bilinear box grids confirming strict McCormick enclosure and boundary exactness (gap = 0)
- Formalized 20 Init-only Lean 4.36.0 theorems including mcCvx1_le_prod, mcCcv1_ge_prod, and mc_envelope_gap_nonneg (ALL_ZERO_BAD)
