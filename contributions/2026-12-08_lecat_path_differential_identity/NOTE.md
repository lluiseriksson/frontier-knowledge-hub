# LECAT: Latent Error Correction for Atmospheric Turbulence Video Restoration (`arXiv:2612.11457`)

- **Cycle:** `#2134` | **Contrib:** `#18800` | **Sweep:** `#20586`
- **Opportunity ID:** `OPP-2026-12-08-20616`
- **Domain:** `Latent Turbulence Video Restoration & Path Differentials (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_lecat_path_differential_identity.py`](./verify_lecat_path_differential_identity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=590ebcbd5d0f44dd9eaccf4d298c0613072f7aa496dc041b5157cc65504abf2d`
- **Lean 4.36.0 Module:** [`lean/LecatPathDifferentialIdentity.lean`](./lean/LecatPathDifferentialIdentity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact discrete training-path differential dY - dY_tan = dlam * (dC - dU) and nonnegative gated latent updates.

- Verified 3 exact-Q finite-vs-tangent interpolated training-path differentials confirming exact bilinear remainder cancellation
- Formalized 20 Init-only Lean 4.36.0 theorems including blendY_finite_diff, blendY_exact_tan_at_zero_dlam, and latentUpd_mono_dh (ALL_ZERO_BAD)
