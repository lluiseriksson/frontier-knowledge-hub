# Adaptive Spherical Framelet-TV Regularization on Nested Spherical Designs (`arXiv:2612.17168`)

- **Cycle:** `#3576` | **Contrib:** `#27691` | **Sweep:** `#30927`
- **Opportunity ID:** `OPP-2026-12-11-30387`
- **Domain:** `Numerical Analysis (math.NA)`
- **Python Verifier (`-W error`):** [`verify_adaptive_spherical_framelet_tv.py`](./verify_adaptive_spherical_framelet_tv.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4ef5f165d39824daf6c651c1fcaedc7ddaaf9c455e7919367084af000c4325dc`
- **Lean 4.36.0 Module:** [`AdaptiveSphericalFrameletTv.lean`](./AdaptiveSphericalFrameletTv.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies ASFTV spherical restoration on nested T-designs (eq:T-design, eq:nested-design-hierarchy, eq:K-bound): inductive spherical-harmonic subspace dim sum_{l=0}^L (2l+1) = (L+1)^2, normalized T-design quadrature unity, and weighted graph-gradient spectral bound B_grad.

- Verified 3 exact-Q spherical-harmonics suites confirming dim(Pi_L) = (L+1)^2, nested T-design quadrature, and Loris-Verhoeven spectral norm bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including spherical_harmonic_dim_inductive_step, parseval_energy_conservation, and bandlimit_l25_dim_676 (ALL_ZERO_BAD)
