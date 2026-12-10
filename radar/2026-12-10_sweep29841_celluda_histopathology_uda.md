# Sweep #29841 — CellUDA: Unsupervised Domain Adaptation for Cell Classification in Histopathology (`arXiv:2612.15465`, Cycle #3380)

- **Date:** 2026-12-10
- **Paper:** *CellUDA: Unsupervised Domain Adaptation for Cell Classification in Histopathology*, `arXiv:2612.15465` (`Computer Vision and Pattern Recognition (cs.CV)`)
- **Contribution:** [#26750 — `contributions/2026-12-10_celluda_histopathology_uda/NOTE.md`](../contributions/2026-12-10_celluda_histopathology_uda/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29746` | **Verifier SHA-256:** `6456ff1be0279c075b6149654527d02bee475493a1ea51f0e27bbf9f38b16a37`
- **Verification:** **CLEAN PASS** — `python -W error verify_celluda_histopathology_uda.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CelludaHistopathologyUda.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q histopathology UDA suites confirming EMA convex preservation, pseudo-label threshold filtering, and multi-class macro-F1 bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including ema_convex_lower, ema_convex_upper, and f1_num_le_denom (ALL_ZERO_BAD)
