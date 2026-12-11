# Sweep #30951 — GlycINN: Stellar Population Inference from Optical Spectra with Conditional Invertible Neural Networks (`arXiv:2612.17117`, Cycle #3600)

- **Date:** 2026-12-11
- **Paper:** *GlycINN: Stellar Population Inference from Optical Spectra with Conditional Invertible Neural Networks*, `arXiv:2612.17117` (`Astrophysics of Galaxies (astro-ph.GA); Instrumentation (astro-ph.IM)`)
- **Contribution:** [#27715 — `contributions/2026-12-11_glycinn_cinn_stellar_spectra/NOTE.md`](../contributions/2026-12-11_glycinn_cinn_stellar_spectra/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30411` | **Verifier SHA-256:** `635331255a056274c8aed8c1563a01728bab590381a73cb9e7db50bc3b0fcc17`
- **Verification:** **CLEAN PASS** — `python -W error verify_glycinn_cinn_stellar_spectra.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GlycinnCinnStellarSpectra.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q SBI-spectroscopy suites confirming S/N=20 precision, delayed-tau enrichment brackets, and variance-regularized NLL loss monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems including weighted_average_bracket, rms_dex_below_one_fifth, and metallicity_enrichment_monotone (ALL_ZERO_BAD)
