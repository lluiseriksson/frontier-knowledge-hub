# Sweep #30384 — Unlocking HST's Stellar Treasure Trove: Long-term Near-infrared Spectral Variability of TRAPPIST-1 Suggests Evolving Stellar Activity (`arXiv:2612.17311`, Cycle #3478)

- **Date:** 2026-12-11
- **Paper:** *Unlocking HST's Stellar Treasure Trove: Long-term Near-infrared Spectral Variability of TRAPPIST-1 Suggests Evolving Stellar Activity*, `arXiv:2612.17311` (`Solar and Stellar Astrophysics (astro-ph.SR); Earth and Planetary Astrophysics (astro-ph.EP)`)
- **Contribution:** [#27233 — `contributions/2026-12-11_trappist1_nir_variability/NOTE.md`](../contributions/2026-12-11_trappist1_nir_variability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30289` | **Verifier SHA-256:** `75f146a4a856cbc4ed0b65a5f7d45fb6e7a3a97ba698b5729251128389bef4cf`
- **Verification:** **CLEAN PASS** — `python -W error verify_trappist1_nir_variability.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true Trappist1NirVariability.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q stellar-spectroscopy suites confirming pseudo-continuum interpolation sandwich, two-component spot flux contrast, and HST epoch bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including pseudocont_bounds_ordered, spot_contrast_exact_factor, and scatter_lt_broadband_ppm (ALL_ZERO_BAD)
