# Surface and Internal Modulational Instability in Two-Layer Gravity Waves of Infinite Lower Depth (`arXiv:2612.09381`)

- **Cycle:** `#2974` | **Contrib:** `#24119` | **Sweep:** `#26765`
- **Opportunity ID:** `OPP-2026-12-10-26670`
- **Domain:** `Analysis of PDEs & Fluid Dynamics (math.AP; physics.flu-dyn)`
- **Python Verifier (`-W error`):** [`verify_gravity_waves_limit.py`](./verify_gravity_waves_limit.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ef97ddd6914a09d349d882ccbd579fd1966268f00621bddea34e2ad4de1b0e8a`
- **Lean 4.36.0 Module:** [`TwoLayerGravityWaves.lean`](./TwoLayerGravityWaves.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies bounded long-wave speed Vieta discriminant identity (a_s + a_+)^2 - ((a_s - a_+)^2 + 4*delta*D) = 4*(a_s*a_+ - delta*D) thm:bounded, unconditional discriminant positivity, and exact Theta(r) algebraic cancellation eq:Theta.

- Verified 3 exact-Q suites covering Vieta long-wave phase speed simplicity, exact Theta(r) algebraic cancellation, and constants compatibility
- Formalized 20 Init-only Lean 4.36.0 theorems including vieta_discriminant_identity, discriminant_strictly_pos, and theta_full_cancellation (ALL_ZERO_BAD)
