# Galaxy quenching in the mass--structure--environment space (`arXiv:2612.11239`)

- **Cycle:** `#2217` | **Contrib:** `#18883` | **Sweep:** `#20669`
- **Opportunity ID:** `OPP-2026-12-08-20699`
- **Domain:** `Galaxy Quenching & Environmental Overdensity (astro-ph.GA)`
- **Python Verifier (`-W error`):** [`verify_galaxy_red_fraction_overdensity.py`](./verify_galaxy_red_fraction_overdensity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=919670ff2c96116cf4e11a8b6dad53232a830788450afe94bac0afa0d9873b88`
- **Lean 4.36.0 Module:** [`lean/GalaxyRedFractionOverdensity.lean`](./lean/GalaxyRedFractionOverdensity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Vmax*spec completeness-weighted red fraction bounds 0 <= f_red <= 1 and density contrast lower bound delta >= -1.

- Verified 3 exact-Q SDSS galaxy quenching bins confirming weighted f_red in [0, 1] and overdensity conservation delta + 1 = Sigma / mean
- Formalized 20 Init-only Lean 4.36.0 theorems including wRedNum_le_wTot, overdensNum_ge_neg_mean, and overdensNum_shift (ALL_ZERO_BAD)
