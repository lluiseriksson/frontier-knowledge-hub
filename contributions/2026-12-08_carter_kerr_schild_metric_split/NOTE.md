# Kerr-Schild representation for general separable Carter metrics (`arXiv:2612.11207`)

- **Cycle:** `#2235` | **Contrib:** `#18901` | **Sweep:** `#20687`
- **Opportunity ID:** `OPP-2026-12-08-20717`
- **Domain:** `Carter Separable Spacetimes & Kerr-Schild Geometry (gr-qc, hep-th)`
- **Python Verifier (`-W error`):** [`verify_carter_kerr_schild_metric_split.py`](./verify_carter_kerr_schild_metric_split.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=458530c8f1c9f428e79c38dce46ede88f2eafd17d79a62f1423ace4f9aaf1b46`
- **Lean 4.36.0 Module:** [`lean/CarterKerrSchildMetricSplit.lean`](./lean/CarterKerrSchildMetricSplit.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies separable Carter conformal determinant Sigma = C_mu Z_r - C_r Z_mu, null-frame dual basis inversion, and Kerr-Schild horizon shift.

- Verified 3 exact-Q Carter separable metric frames confirming dual 1-form recovery and Kerr-Schild mass profile
- Formalized 20 Init-only Lean 4.36.0 theorems including inv_dphi_exact, inv_dt_exact, and sigma_antisymm_sectors (ALL_ZERO_BAD)
