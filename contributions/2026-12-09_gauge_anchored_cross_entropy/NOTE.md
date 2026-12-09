# The Structural Bias of l2-Regularized Cross-Entropy Heads in Class-Incremental Learning: Characterization, Limits, and a Gauge-Anchoring Fix (`arXiv:2612.10452`)

- **Cycle:** `#2569` | **Contrib:** `#21459` | **Sweep:** `#23690`
- **Opportunity ID:** `OPP-2026-12-09-23595`
- **Domain:** `Class-Incremental Learning, L2-Regularized Cross-Entropy & Gauge Invariance (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_gauge_anchored_cross_entropy.py`](./verify_gauge_anchored_cross_entropy.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f4f7e37d5d9b14512e17c4c642272cd41303b2e6fb16d7ba16c91dda1c635a18`
- **Lean 4.36.0 Module:** [`lean/GaugeAnchoredCrossEntropy.lean`](./lean/GaugeAnchoredCrossEntropy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact zero-sum head gauge condition sum w_r^dagger = 0 and sum b_r^dagger = 0, symmetric Mahalanobis separation, and L2 head penalty.

- Verified 3 exact-Q zero-sum gauge invariance, Mahalanobis separation symmetry, and L2 regularization penalty checks
- Formalized 20 Init-only Lean 4.36.0 theorems including gauge_sum_two_zero, mahalanobis_symm, and mahalanobis_nonneg (ALL_ZERO_BAD)
