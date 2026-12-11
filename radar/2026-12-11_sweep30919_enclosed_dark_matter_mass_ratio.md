# Sweep #30919 — Enclosed Dark Matter Mass and the Stellar Mass-to-Size Ratio in Nearby Galaxies (`arXiv:2612.17193`, Cycle #3568)

- **Date:** 2026-12-11
- **Paper:** *Enclosed Dark Matter Mass and the Stellar Mass-to-Size Ratio in Nearby Galaxies*, `arXiv:2612.17193` (`Astrophysics of Galaxies (astro-ph.GA)`)
- **Contribution:** [#27683 — `contributions/2026-12-11_enclosed_dark_matter_mass_ratio/NOTE.md`](../contributions/2026-12-11_enclosed_dark_matter_mass_ratio/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30379` | **Verifier SHA-256:** `e43974c45e070665697f34548d14a3b40260c0a84d3200b1129fa66745983e6e`
- **Verification:** **CLEAN PASS** — `python -W error verify_enclosed_dark_matter_mass_ratio.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EnclosedDarkMatterMassRatio.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q galaxy-scaling suites confirming partial Spearman dominance (> 3x residual), Einasto bootstrap CI brackets, and M*/Re compactness scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including partial_spearman_beats_3x_residual, common_slope_272_within_ci, and residual_correlation_symmetric_bound (ALL_ZERO_BAD)
