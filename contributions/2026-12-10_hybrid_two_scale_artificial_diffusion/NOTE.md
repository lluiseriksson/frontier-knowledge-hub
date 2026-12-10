# Analysis of a continuous-trace hybrid two-scale method with residual-based artificial diffusion for convection-diffusion-reaction problems (`arXiv:2612.08346`)

- **Cycle:** `#3342` | **Contrib:** `#25927` | **Sweep:** `#28913`
- **Opportunity ID:** `OPP-2026-12-10-28818`
- **Domain:** `Numerical Analysis (math.NA)`
- **Python Verifier (`-W error`):** [`verify_hybrid_two_scale_artificial_diffusion.py`](./verify_hybrid_two_scale_artificial_diffusion.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=dc16136db0cf8f9b0a83d8a842d253344bce638c6119ef248d9d2027e094bdb0`
- **Lean 4.36.0 Module:** [`HybridTwoScaleArtificialDiffusion.lean`](./HybridTwoScaleArtificialDiffusion.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies discrete periodic skew convection cancellation and coercivity energy identity A(v, v) = eps ||grad v||^2 + rho ||v||^2 (eq:continuous_energy_identity), positive artificial diffusion penalty 7 > 0 (lem:artificial-nonnegativity), and two-scale Poincare norm domination 7/2 <= 9.

- Verified 3 exact-Q finite-element PDE suites confirming periodic skew cancellation, coercivity lower bound, and positive artificial-diffusion contribution 7
- Formalized 20 Init-only Lean 4.36.0 theorems including coercivity_energy_lower, artificial_diff_positive_margin, and poincare_subspace_domination (ALL_ZERO_BAD)
