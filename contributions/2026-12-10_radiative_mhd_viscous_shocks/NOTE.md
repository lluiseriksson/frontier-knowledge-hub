# Stability of viscous shocks in planar non-isentropic radiative magnetohydrodynamics on the half-line with large initial perturbations (`arXiv:2612.09845`)

- **Cycle:** `#2813` | **Contrib:** `#23203` | **Sweep:** `#25714`
- **Opportunity ID:** `OPP-2026-12-10-25619`
- **Domain:** `Hyperbolic PDEs & Magnetohydrodynamics, Radiative Viscous Shocks (math.AP)`
- **Python Verifier (`-W error`):** [`verify_radiative_mhd_eos.py`](./verify_radiative_mhd_eos.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9810f8626c7fbb05f8991b7aa90c784537ee308296b454906b7d6a439882f922`
- **Lean 4.36.0 Module:** [`lean/RadiativeMHDShocks.lean`](./lean/RadiativeMHDShocks.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact radiative Maxwell compatibility (de/dv = th*dP/dth - P, Gruneisen [14321/9465..3788/2715]), Gibbs adiabatic derivative (-66/155), and inflection barrier (481/5760).

- Verified 3 exact-Q suites covering radiative-ideal gas Maxwell identity, total energy/Gibbs adiabatic compatibility, and non-degeneracy inflection barrier
- Formalized 20 Init-only Lean 4.36.0 theorems including maxwell_radiative_identity, gruneisen_upper_ideal, and inflec_barrier_pos (ALL_ZERO_BAD)
