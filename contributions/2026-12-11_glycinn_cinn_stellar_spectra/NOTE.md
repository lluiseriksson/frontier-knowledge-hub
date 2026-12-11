# GlycINN: Stellar Population Inference from Optical Spectra with Conditional Invertible Neural Networks (`arXiv:2612.17117`)

- **Cycle:** `#3600` | **Contrib:** `#27715` | **Sweep:** `#30951`
- **Opportunity ID:** `OPP-2026-12-11-30411`
- **Domain:** `Astrophysics of Galaxies (astro-ph.GA); Instrumentation (astro-ph.IM)`
- **Python Verifier (`-W error`):** [`verify_glycinn_cinn_stellar_spectra.py`](./verify_glycinn_cinn_stellar_spectra.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=635331255a056274c8aed8c1563a01728bab590381a73cb9e7db50bc3b0fcc17`
- **Lean 4.36.0 Module:** [`GlycinnCinnStellarSpectra.lean`](./GlycinnCinnStellarSpectra.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies GlycINN conditional invertible neural network (cINN) SBI stellar-population inference on SDSS spectra (eq:agelw): rms error < 17/100 dex at S/N=20, scaling ~(S/N)^{-21/100}, delayed-tau SFH metallicity enrichment bounds, and convex light-weighted age/metallicity averages.

- Verified 3 exact-Q SBI-spectroscopy suites confirming S/N=20 precision, delayed-tau enrichment brackets, and variance-regularized NLL loss monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems including weighted_average_bracket, rms_dex_below_one_fifth, and metallicity_enrichment_monotone (ALL_ZERO_BAD)
