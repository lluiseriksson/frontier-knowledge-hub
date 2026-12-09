# Sweep #23653 — A Symmetric and Asymptotic-Preserving Exponential Wave Integrator for the Nonlinear Schrodinger Equation with Wave Operator (`arXiv:2612.10580`, Cycle #2532)

- **Date:** 2026-12-09
- **Paper:** *A Symmetric and Asymptotic-Preserving Exponential Wave Integrator for the Nonlinear Schrodinger Equation with Wave Operator*, `arXiv:2612.10580` (`Nonlinear Schrodinger Wave Operator, Symmetric AP-EWI & Invariants (math.NA)`)
- **Contribution:** [#21422 — `contributions/2026-12-09_nlsw_asymptotic_wave_integrator/NOTE.md`](../contributions/2026-12-09_nlsw_asymptotic_wave_integrator/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23558` | **Verifier SHA-256:** `eaba46c4e85e9bc9158365ff672df05d4da8294f83c2bc9d836649c68b019f13`
- **Verification:** **CLEAN PASS** — `python -W error verify_nlsw_asymptotic_wave_integrator.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NlswAsymptoticWaveIntegrator.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q NLSW mass conservation, Hamiltonian energy balance, and symmetric time-reversal modulus checks
- Formalized 20 Init-only Lean 4.36.0 theorems including nlsw_defocusing_energy_nonneg, cayley_mod_sq_pos, and mass_corr_nls_limit (ALL_ZERO_BAD)
