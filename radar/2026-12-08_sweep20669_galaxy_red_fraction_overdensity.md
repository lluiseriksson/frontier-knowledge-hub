# Sweep #20669 — Galaxy quenching in the mass--structure--environment space (`arXiv:2612.11239`, Cycle #2217)

- **Date:** 2026-12-08
- **Paper:** *Galaxy quenching in the mass--structure--environment space*, `arXiv:2612.11239` (`Galaxy Quenching & Environmental Overdensity (astro-ph.GA)`)
- **Contribution:** [#18883 — `contributions/2026-12-08_galaxy_red_fraction_overdensity/NOTE.md`](../contributions/2026-12-08_galaxy_red_fraction_overdensity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20699` | **Verifier SHA-256:** `919670ff2c96116cf4e11a8b6dad53232a830788450afe94bac0afa0d9873b88`
- **Verification:** **CLEAN PASS** — `python -W error verify_galaxy_red_fraction_overdensity.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GalaxyRedFractionOverdensity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q SDSS galaxy quenching bins confirming weighted f_red in [0, 1] and overdensity conservation delta + 1 = Sigma / mean
- Formalized 20 Init-only Lean 4.36.0 theorems including wRedNum_le_wTot, overdensNum_ge_neg_mean, and overdensNum_shift (ALL_ZERO_BAD)
