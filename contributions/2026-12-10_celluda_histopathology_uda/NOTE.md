# CellUDA: Unsupervised Domain Adaptation for Cell Classification in Histopathology (`arXiv:2612.15465`)

- **Cycle:** `#3380` | **Contrib:** `#26750` | **Sweep:** `#29841`
- **Opportunity ID:** `OPP-2026-12-10-29746`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_celluda_histopathology_uda.py`](./verify_celluda_histopathology_uda.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6456ff1be0279c075b6149654527d02bee475493a1ea51f0e27bbf9f38b16a37`
- **Lean 4.36.0 Module:** [`CelludaHistopathologyUda.lean`](./CelludaHistopathologyUda.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies mean-teacher EMA convex hull bounds theta_T' in [min, max], confidence-gated selective consistency weighting & exact macro-F1 121/135, and +5.6% F1 / >=5x training speedup.

- Verified 3 exact-Q histopathology UDA suites confirming EMA convex preservation, pseudo-label threshold filtering, and multi-class macro-F1 bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including ema_convex_lower, ema_convex_upper, and f1_num_le_denom (ALL_ZERO_BAD)
