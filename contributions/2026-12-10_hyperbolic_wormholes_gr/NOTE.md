# Traversable Hyperbolic Wormholes with Exterior Anti-Schwarzschild Vacua: Pure Surface-Tension Thin Shells and Bounded Bulk Exotic Deficit (`arXiv:2612.09265`)

- **Cycle:** `#3029` | **Contrib:** `#24544` | **Sweep:** `#27265`
- **Opportunity ID:** `OPP-2026-12-10-27170`
- **Domain:** `General Relativity and Quantum Cosmology (gr-qc)`
- **Python Verifier (`-W error`):** [`verify_hyperbolic_wormholes.py`](./verify_hyperbolic_wormholes.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8968c29f8ba40fa99adb3a739e39cbc5ecf3b9e6fe9ed1c6c2a0d05654e03e5a`
- **Lean 4.36.0 Module:** [`HyperbolicWormholesGR.lean`](./HyperbolicWormholesGR.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Einstein field equations EFE_rho + EFE_Pr = NEC_r_gen, throat flare-out NEC violation -(1 - beta'(r_0))/r_0^2 < 0 NEC_r_throat, and Anti-Schwarzschild metric positivity r^2 > r_0^2 beta_A.

- Verified 3 exact-Q GR tensor suites covering hyperbolic wormhole NEC identities, throat flare-out bounds, and bulk exotic energy deficits
- Formalized 20 Init-only Lean 4.36.0 theorems including radial_nec_cleared_identity, radial_nec_throat_identity, and exterior_metric_positive (ALL_ZERO_BAD)
