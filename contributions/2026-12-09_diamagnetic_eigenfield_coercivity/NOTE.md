# Magnetic Eigenfields of Bound Electrons: Spectral Theory and Two Simple Model Systems (`arXiv:2612.11044`)

- **Cycle:** `#2305` | **Contrib:** `#19651` | **Sweep:** `#21647`
- **Opportunity ID:** `OPP-2026-12-09-21677`
- **Domain:** `Diamagnetic Eigenfield Spectral Theory (physics.chem-ph)`
- **Python Verifier (`-W error`):** [`verify_diamagnetic_eigenfield_coercivity.py`](./verify_diamagnetic_eigenfield_coercivity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=304a128031b264ba89d4218cc02695d3fd77893e251835daf020ddeb13705614`
- **Lean 4.36.0 Module:** [`lean/DiamagneticEigenfieldCoercivity.lean`](./lean/DiamagneticEigenfieldCoercivity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies second-order diamagnetic energy Schur coercivity a*(a*x^2 + 2*b*x*y + d*y^2) = (a*x + b*y)^2 + (a*d - b^2)*y^2 >= 0 for positive principal minors.

- Verified 3 exact-Q diamagnetic quadratic forms confirming nonpositive current spectrum and Sylvester determinant coercivity
- Formalized 20 Init-only Lean 4.36.0 theorems including quadForm_schur, quadForm_nonneg, and minorDet_scale (ALL_ZERO_BAD)
