# Sweep #25714 — Stability of viscous shocks in planar non-isentropic radiative magnetohydrodynamics on the half-line with large initial perturbations (`arXiv:2612.09845`, Cycle #2813)

- **Date:** 2026-12-10
- **Paper:** *Stability of viscous shocks in planar non-isentropic radiative magnetohydrodynamics on the half-line with large initial perturbations*, `arXiv:2612.09845` (`Hyperbolic PDEs & Magnetohydrodynamics, Radiative Viscous Shocks (math.AP)`)
- **Contribution:** [#23203 — `contributions/2026-12-10_radiative_mhd_viscous_shocks/NOTE.md`](../contributions/2026-12-10_radiative_mhd_viscous_shocks/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25619` | **Verifier SHA-256:** `9810f8626c7fbb05f8991b7aa90c784537ee308296b454906b7d6a439882f922`
- **Verification:** **CLEAN PASS** — `python -W error verify_radiative_mhd_eos.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RadiativeMHDShocks.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering radiative-ideal gas Maxwell identity, total energy/Gibbs adiabatic compatibility, and non-degeneracy inflection barrier
- Formalized 20 Init-only Lean 4.36.0 theorems including maxwell_radiative_identity, gruneisen_upper_ideal, and inflec_barrier_pos (ALL_ZERO_BAD)
