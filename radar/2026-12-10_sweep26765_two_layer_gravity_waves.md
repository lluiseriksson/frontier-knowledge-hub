# Sweep #26765 — Surface and Internal Modulational Instability in Two-Layer Gravity Waves of Infinite Lower Depth (`arXiv:2612.09381`, Cycle #2974)

- **Date:** 2026-12-10
- **Paper:** *Surface and Internal Modulational Instability in Two-Layer Gravity Waves of Infinite Lower Depth*, `arXiv:2612.09381` (`Analysis of PDEs & Fluid Dynamics (math.AP; physics.flu-dyn)`)
- **Contribution:** [#24119 — `contributions/2026-12-10_two_layer_gravity_waves/NOTE.md`](../contributions/2026-12-10_two_layer_gravity_waves/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26670` | **Verifier SHA-256:** `ef97ddd6914a09d349d882ccbd579fd1966268f00621bddea34e2ad4de1b0e8a`
- **Verification:** **CLEAN PASS** — `python -W error verify_gravity_waves_limit.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TwoLayerGravityWaves.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering Vieta long-wave phase speed simplicity, exact Theta(r) algebraic cancellation, and constants compatibility
- Formalized 20 Init-only Lean 4.36.0 theorems including vieta_discriminant_identity, discriminant_strictly_pos, and theta_full_cancellation (ALL_ZERO_BAD)
