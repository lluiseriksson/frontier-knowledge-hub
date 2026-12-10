# Sweep #28878 — Large scale spectroscopy of quantum matter with quasiparticle neural quantum states (`arXiv:2612.08449`, Cycle #3307)

- **Date:** 2026-12-10
- **Paper:** *Large scale spectroscopy of quantum matter with quasiparticle neural quantum states*, `arXiv:2612.08449` (`Strongly Correlated Electrons / Quantum Physics (cond-mat.str-el; quant-ph)`)
- **Contribution:** [#25892 — `contributions/2026-12-10_quasiparticle_nqs_spectroscopy/NOTE.md`](../contributions/2026-12-10_quasiparticle_nqs_spectroscopy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28783` | **Verifier SHA-256:** `0590b19d9d2380e492d8d0f935ac7299feb9dd87bd49e56f1d8428be30f6268d`
- **Verification:** **CLEAN PASS** — `python -W error verify_quasiparticle_nqs_spectroscopy.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QuasiparticleNqsSpectroscopy.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q many-body quantum suites confirming GEVP Rayleigh-Ritz variational bracketing, positive Gram overlap 185/144, and Bloch Fourier amplitudes
- Formalized 20 Init-only Lean 4.36.0 theorems including gram_norm_nonneg, rayleigh_variational_lower, and variational_bounds_squeeze (ALL_ZERO_BAD)
