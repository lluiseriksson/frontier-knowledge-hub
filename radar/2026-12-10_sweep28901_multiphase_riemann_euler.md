# Sweep #28901 — Multiphase fluid flows on Riemannian manifolds with boundary (`arXiv:2612.08396`, Cycle #3330)

- **Date:** 2026-12-10
- **Paper:** *Multiphase fluid flows on Riemannian manifolds with boundary*, `arXiv:2612.08396` (`Differential Geometry / Analysis of PDEs (math.DG; math.AP)`)
- **Contribution:** [#25915 — `contributions/2026-12-10_multiphase_riemann_euler/NOTE.md`](../contributions/2026-12-10_multiphase_riemann_euler/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28806` | **Verifier SHA-256:** `db3eb70c0d47844dbe07ba6deb9b635c5c47b9ad98c115afea7cc53654c6873f`
- **Verification:** **CLEAN PASS** — `python -W error verify_multiphase_riemann_euler.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MultiphaseRiemannEuler.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q geometric-PDE suites confirming discrete multiphase divergence cancellation, mass conservation 10, and kinetic energy splitting 17
- Formalized 20 Init-only Lean 4.36.0 theorems including phase_mass_conservation, total_flux_div_free, and kinetic_energy_nonneg (ALL_ZERO_BAD)
