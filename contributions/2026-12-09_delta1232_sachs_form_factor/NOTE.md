# Explicit Delta(1232) excitation in inclusive electron-12C scattering (`arXiv:2612.10218`)

- **Cycle:** `#2649` | **Contrib:** `#21884` | **Sweep:** `#24215`
- **Opportunity ID:** `OPP-2026-12-09-24120`
- **Domain:** `Nuclear Theory, Electroweak Delta(1232) Form Factors (nucl-th)`
- **Python Verifier (`-W error`):** [`verify_delta1232_sachs_form_factor.py`](./verify_delta1232_sachs_form_factor.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=dd16cc67910ada21205d0f919cf4fcc43a60f06940bff9758dfc7d2128570767`
- **Lean 4.36.0 Module:** [`lean/Delta1232SachsFormFactor.lean`](./lean/Delta1232SachsFormFactor.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies vector transition relation M_Delta*C_4^V + M_N*C_3^V = 0, dipole-modified denominator (1+r)^2*(1+r/4) >= 1 + (9/4)r, and Rosenbluth linearity.

- Verified 3 exact-Q N->Delta(1232) Sachs form-factor attenuation, inclusive QE+Delta+Int Rosenbluth additivity, and cubic denominator lower bound checks
- Formalized 20 Init-only Lean 4.36.0 theorems including mdd_linear_lower_bound, c4_c3_ratio_zero_residual, and rosenbluth_additive_decomp (ALL_ZERO_BAD)
