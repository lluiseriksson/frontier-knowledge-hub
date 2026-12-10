# Sweep #27265 — Traversable Hyperbolic Wormholes with Exterior Anti-Schwarzschild Vacua: Pure Surface-Tension Thin Shells and Bounded Bulk Exotic Deficit (`arXiv:2612.09265`, Cycle #3029)

- **Date:** 2026-12-10
- **Paper:** *Traversable Hyperbolic Wormholes with Exterior Anti-Schwarzschild Vacua: Pure Surface-Tension Thin Shells and Bounded Bulk Exotic Deficit*, `arXiv:2612.09265` (`General Relativity and Quantum Cosmology (gr-qc)`)
- **Contribution:** [#24544 — `contributions/2026-12-10_hyperbolic_wormholes_gr/NOTE.md`](../contributions/2026-12-10_hyperbolic_wormholes_gr/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27170` | **Verifier SHA-256:** `8968c29f8ba40fa99adb3a739e39cbc5ecf3b9e6fe9ed1c6c2a0d05654e03e5a`
- **Verification:** **CLEAN PASS** — `python -W error verify_hyperbolic_wormholes.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HyperbolicWormholesGR.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q GR tensor suites covering hyperbolic wormhole NEC identities, throat flare-out bounds, and bulk exotic energy deficits
- Formalized 20 Init-only Lean 4.36.0 theorems including radial_nec_cleared_identity, radial_nec_throat_identity, and exterior_metric_positive (ALL_ZERO_BAD)
