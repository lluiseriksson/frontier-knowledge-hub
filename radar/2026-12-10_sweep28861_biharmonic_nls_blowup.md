# Sweep #28861 — Finite-time blow-up of radial negative-energy solutions for the mass-critical biharmonic nonlinear Schrodinger equation (`arXiv:2612.08503`, Cycle #3290)

- **Date:** 2026-12-10
- **Paper:** *Finite-time blow-up of radial negative-energy solutions for the mass-critical biharmonic nonlinear Schrodinger equation*, `arXiv:2612.08503` (`Analysis of PDEs (math.AP)`)
- **Contribution:** [#25875 — `contributions/2026-12-10_biharmonic_nls_blowup/NOTE.md`](../contributions/2026-12-10_biharmonic_nls_blowup/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28766` | **Verifier SHA-256:** `68ba97d8b5f167997ddf0c85e9d3331a4e2ef7400409e32fed5fb03a138a7be6`
- **Verification:** **CLEAN PASS** — `python -W error verify_biharmonic_nls_blowup.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BiharmonicNlsBlowup.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q dispersive PDE suites confirming mass-critical exponent scaling invariance, finite-time virial blow-up threshold t*=3/4, and exact Pohozaev E(Q)=0
- Formalized 20 Init-only Lean 4.36.0 theorems including negative_energy_virial_drop, scaling_exponent_mass_critical, and potential_dominates_kinetic (ALL_ZERO_BAD)
