# Overcoming Coherent Rayleigh Speckle Limitations for Resolution Beyond the Sparrow Criterion (`arXiv:2612.11380`)

- **Cycle:** `#2168` | **Contrib:** `#18834` | **Sweep:** `#20620`
- **Opportunity ID:** `OPP-2026-12-08-20650`
- **Domain:** `Rayleigh Speckle Suppression & Diffraction Imaging (physics.optics)`
- **Python Verifier (`-W error`):** [`verify_speckle_coherent_contrast_bounds.py`](./verify_speckle_coherent_contrast_bounds.py) — `CHECKS=4`, `OVERALL: ALL PASS`, `CERT_SHA256=5c15d66e6f3c226ea3ca691aca30bbbca64cf930fcf2ac857a75346bd8d36743`
- **Lean 4.36.0 Module:** [`lean/SpeckleCoherentContrastBounds.lean`](./lean/SpeckleCoherentContrastBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies coherent vs. incoherent intensity decomposition J_coh = J_incoh + 2 a1 a2, destructive interference zero, and J_coh <= 2 J_incoh.

- Verified 4 exact-Q two-source amplitude transport regimes bounded cleanly by twice the incoherent sum
- Formalized 20 Init-only Lean 4.36.0 theorems including jCoh2_decomp, jCoh2_le_twice_incoh, and jCoh2_constructive (ALL_ZERO_BAD)
