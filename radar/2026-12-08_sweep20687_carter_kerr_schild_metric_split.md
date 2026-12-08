# Sweep #20687 — Kerr-Schild representation for general separable Carter metrics (`arXiv:2612.11207`, Cycle #2235)

- **Date:** 2026-12-08
- **Paper:** *Kerr-Schild representation for general separable Carter metrics*, `arXiv:2612.11207` (`Carter Separable Spacetimes & Kerr-Schild Geometry (gr-qc, hep-th)`)
- **Contribution:** [#18901 — `contributions/2026-12-08_carter_kerr_schild_metric_split/NOTE.md`](../contributions/2026-12-08_carter_kerr_schild_metric_split/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20717` | **Verifier SHA-256:** `458530c8f1c9f428e79c38dce46ede88f2eafd17d79a62f1423ace4f9aaf1b46`
- **Verification:** **CLEAN PASS** — `python -W error verify_carter_kerr_schild_metric_split.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CarterKerrSchildMetricSplit.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Carter separable metric frames confirming dual 1-form recovery and Kerr-Schild mass profile
- Formalized 20 Init-only Lean 4.36.0 theorems including inv_dphi_exact, inv_dt_exact, and sigma_antisymm_sectors (ALL_ZERO_BAD)
