# Sweep #23690 — The Structural Bias of l2-Regularized Cross-Entropy Heads in Class-Incremental Learning: Characterization, Limits, and a Gauge-Anchoring Fix (`arXiv:2612.10452`, Cycle #2569)

- **Date:** 2026-12-09
- **Paper:** *The Structural Bias of l2-Regularized Cross-Entropy Heads in Class-Incremental Learning: Characterization, Limits, and a Gauge-Anchoring Fix*, `arXiv:2612.10452` (`Class-Incremental Learning, L2-Regularized Cross-Entropy & Gauge Invariance (cs.LG)`)
- **Contribution:** [#21459 — `contributions/2026-12-09_gauge_anchored_cross_entropy/NOTE.md`](../contributions/2026-12-09_gauge_anchored_cross_entropy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23595` | **Verifier SHA-256:** `f4f7e37d5d9b14512e17c4c642272cd41303b2e6fb16d7ba16c91dda1c635a18`
- **Verification:** **CLEAN PASS** — `python -W error verify_gauge_anchored_cross_entropy.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GaugeAnchoredCrossEntropy.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q zero-sum gauge invariance, Mahalanobis separation symmetry, and L2 regularization penalty checks
- Formalized 20 Init-only Lean 4.36.0 theorems including gauge_sum_two_zero, mahalanobis_symm, and mahalanobis_nonneg (ALL_ZERO_BAD)
