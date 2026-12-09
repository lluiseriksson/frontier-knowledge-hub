# A Symmetric and Asymptotic-Preserving Exponential Wave Integrator for the Nonlinear Schrodinger Equation with Wave Operator (`arXiv:2612.10580`)

- **Cycle:** `#2532` | **Contrib:** `#21422` | **Sweep:** `#23653`
- **Opportunity ID:** `OPP-2026-12-09-23558`
- **Domain:** `Nonlinear Schrodinger Wave Operator, Symmetric AP-EWI & Invariants (math.NA)`
- **Python Verifier (`-W error`):** [`verify_nlsw_asymptotic_wave_integrator.py`](./verify_nlsw_asymptotic_wave_integrator.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=eaba46c4e85e9bc9158365ff672df05d4da8294f83c2bc9d836649c68b019f13`
- **Lean 4.36.0 Module:** [`lean/NlswAsymptoticWaveIntegrator.lean`](./lean/NlswAsymptoticWaveIntegrator.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact plane-wave mass invariant M(t), NLSW Hamiltonian energy E(t), and symmetric Cayley unitary modulus |(1-ih)/(1+ih)|^2 = 1.

- Verified 3 exact-Q NLSW mass conservation, Hamiltonian energy balance, and symmetric time-reversal modulus checks
- Formalized 20 Init-only Lean 4.36.0 theorems including nlsw_defocusing_energy_nonneg, cayley_mod_sq_pos, and mass_corr_nls_limit (ALL_ZERO_BAD)
