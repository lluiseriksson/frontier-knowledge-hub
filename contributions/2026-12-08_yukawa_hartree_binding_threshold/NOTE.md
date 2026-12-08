# The Yukawa--Hartree problem at fixed mass: sharp binding threshold, uniqueness of ground states, and comparison principle (`arXiv:2612.10957`)

- **Cycle:** `#1932` | **Contrib:** `#18443` | **Sweep:** `#19939`
- **Opportunity ID:** `OPP-2026-12-08-19969`
- **Domain:** `Nonlinear Dispersive PDEs & Quantum Physics (math.AP)`
- **Python Verifier (`-W error`):** [`verify_yukawa_hartree_binding_threshold.py`](./verify_yukawa_hartree_binding_threshold.py) — `CHECKS=162`, `OVERALL: ALL PASS`, `CERT_SHA256=87da319ae2ecbc44175c8184fc3926f1659a531fccbf9041ef2d4899c4c45173`
- **Lean 4.36.0 Module:** [`lean/YukawaHartreeBindingThreshold.lean`](./lean/YukawaHartreeBindingThreshold.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes sharp binding threshold N > N_c, ground-state uniqueness, frequency floor omega(N) >= mu^2 (N/N_c), and linearized operator factorization L_+ = (A+cQ)A^{-1}(A-2cQ).

- Verified 162 exact-Q virial non-binding margins, strict Lagrange frequency floors above N_c, and screened operator comparison signs
- Formalized 20 Init-only Lean 4.36.0 theorems covering sharp_energy_nonneg, omega_strict_excess, and yukawa_operator_factor_expand (ALL_ZERO_BAD)
