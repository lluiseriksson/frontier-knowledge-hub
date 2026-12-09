# Polar quasinormal modes and quasibound states of black holes in quadratic gravity (`arXiv:2612.10236`)

- **Cycle:** `#2644` | **Contrib:** `#21879` | **Sweep:** `#24210`
- **Opportunity ID:** `OPP-2026-12-09-24115`
- **Domain:** `General Relativity and Quantum Cosmology (gr-qc, hep-th)`
- **Python Verifier (`-W error`):** [`verify_quadratic_gravity_spin2_qnm.py`](./verify_quadratic_gravity_spin2_qnm.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d228114cbc6ce6eb8cd51231fa20cd64f77eaeb6f624789916a686578a9b6eb2`
- **Lean 4.36.0 Module:** [`lean/QuadraticGravitySpin2Qnm.lean`](./lean/QuadraticGravitySpin2Qnm.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies massive spin-2 mu^2 = 1/(2*alpha) & spin-0 m_0^2 = 1/(6*beta) mass duality, conformal trace-decoupling 3*beta = alpha, and FP mass positivity.

- Verified 3 exact-Q Jordan-frame mass duality mu^2/m0^2 = 3*beta/alpha, conformal balance mu^2 = m0^2 = 5/6, and Fierz-Pauli traceless potential checks
- Formalized 20 Init-only Lean 4.36.0 theorems including conformal_balance_trace_zero, degenerate_mass_at_conformal, and aux_scalar_pot_strict_pos_excited (ALL_ZERO_BAD)
