# Sweep #20603 — Standard Crosses (+) and tracks (=): using jet-powered radio sources to constrain Cosmic Birefringence (`arXiv:2612.11407`, Cycle #2151)

- **Date:** 2026-12-08
- **Paper:** *Standard Crosses (+) and tracks (=): using jet-powered radio sources to constrain Cosmic Birefringence*, `arXiv:2612.11407` (`Cosmic Birefringence & Axion Electrodynamics (astro-ph.CO, astro-ph.GA)`)
- **Contribution:** [#18817 — `contributions/2026-12-08_cosmic_birefringence_crosses_ratio/NOTE.md`](../contributions/2026-12-08_cosmic_birefringence_crosses_ratio/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20633` | **Verifier SHA-256:** `1ca359e4b2f7facd1a1d5433d9fadc329831eac7d99e93886b073c046d703a65`
- **Verification:** **CLEAN PASS** — `python -W error verify_cosmic_birefringence_crosses_ratio.py` -> `CHECKS=4`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CosmicBirefringenceCrossesRatio.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 4 exact-Q birefringence angle histories and affine ratio R(z) cancellations against R(z_rec) = 1
- Formalized 20 Init-only Lean 4.36.0 theorems including birefNum_telescope, ratio_cross_cancel, and birefNum_antisymm (ALL_ZERO_BAD)
