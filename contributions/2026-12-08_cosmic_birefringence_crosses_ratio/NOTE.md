# Standard Crosses (+) and tracks (=): using jet-powered radio sources to constrain Cosmic Birefringence (`arXiv:2612.11407`)

- **Cycle:** `#2151` | **Contrib:** `#18817` | **Sweep:** `#20603`
- **Opportunity ID:** `OPP-2026-12-08-20633`
- **Domain:** `Cosmic Birefringence & Axion Electrodynamics (astro-ph.CO, astro-ph.GA)`
- **Python Verifier (`-W error`):** [`verify_cosmic_birefringence_crosses_ratio.py`](./verify_cosmic_birefringence_crosses_ratio.py) — `CHECKS=4`, `OVERALL: ALL PASS`, `CERT_SHA256=1ca359e4b2f7facd1a1d5433d9fadc329831eac7d99e93886b073c046d703a65`
- **Lean 4.36.0 Module:** [`lean/CosmicBirefringenceCrossesRatio.lean`](./lean/CosmicBirefringenceCrossesRatio.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies axion-photon polarization rotation beta(z) = (g/2)(phi0 - phi(z)), additive telescoping, and normalized CMB ratio R(z).

- Verified 4 exact-Q birefringence angle histories and affine ratio R(z) cancellations against R(z_rec) = 1
- Formalized 20 Init-only Lean 4.36.0 theorems including birefNum_telescope, ratio_cross_cancel, and birefNum_antisymm (ALL_ZERO_BAD)
