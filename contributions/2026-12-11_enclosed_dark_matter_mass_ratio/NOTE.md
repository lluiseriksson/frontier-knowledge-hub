# Enclosed Dark Matter Mass and the Stellar Mass-to-Size Ratio in Nearby Galaxies (`arXiv:2612.17193`)

- **Cycle:** `#3568` | **Contrib:** `#27683` | **Sweep:** `#30919`
- **Opportunity ID:** `OPP-2026-12-11-30379`
- **Domain:** `Astrophysics of Galaxies (astro-ph.GA)`
- **Python Verifier (`-W error`):** [`verify_enclosed_dark_matter_mass_ratio.py`](./verify_enclosed_dark_matter_mass_ratio.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e43974c45e070665697f34548d14a3b40260c0a84d3200b1129fa66745983e6e`
- **Lean 4.36.0 Module:** [`EnclosedDarkMatterMassRatio.lean`](./EnclosedDarkMatterMassRatio.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies enclosed dark-matter scaling across 136 nearby galaxies & 4 radial apertures (2, 5, 10, 20 kpc; eq:einasto-ratio): partial Spearman 0.200-0.238 (> 3x residual |rho| <= 0.065), universal log-log slope 272/1000 in 95% CI [160/1000, 389/1000], and F(10 kpc) = 1 normalization.

- Verified 3 exact-Q galaxy-scaling suites confirming partial Spearman dominance (> 3x residual), Einasto bootstrap CI brackets, and M*/Re compactness scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including partial_spearman_beats_3x_residual, common_slope_272_within_ci, and residual_correlation_symmetric_bound (ALL_ZERO_BAD)
