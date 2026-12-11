# Unlocking HST's Stellar Treasure Trove: Long-term Near-infrared Spectral Variability of TRAPPIST-1 Suggests Evolving Stellar Activity (`arXiv:2612.17311`)

- **Cycle:** `#3478` | **Contrib:** `#27233` | **Sweep:** `#30384`
- **Opportunity ID:** `OPP-2026-12-11-30289`
- **Domain:** `Solar and Stellar Astrophysics (astro-ph.SR); Earth and Planetary Astrophysics (astro-ph.EP)`
- **Python Verifier (`-W error`):** [`verify_trappist1_nir_variability.py`](./verify_trappist1_nir_variability.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=75f146a4a856cbc4ed0b65a5f7d45fb6e7a3a97ba698b5729251128389bef4cf`
- **Lean 4.36.0 Module:** [`Trappist1NirVariability.lean`](./Trappist1NirVariability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Paschen-beta pseudo-continuum linear interpolation convexity (eq:PaB_pseudocont), two-component stellar spot contrast factor df(1 - alpha)F_phot, and 9-epoch 4.2-yr HST bounds (>=1.06% broadband, 170-320 ppm scatter, dT < 28 K).

- Verified 3 exact-Q stellar-spectroscopy suites confirming pseudo-continuum interpolation sandwich, two-component spot flux contrast, and HST epoch bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including pseudocont_bounds_ordered, spot_contrast_exact_factor, and scatter_lt_broadband_ppm (ALL_ZERO_BAD)
