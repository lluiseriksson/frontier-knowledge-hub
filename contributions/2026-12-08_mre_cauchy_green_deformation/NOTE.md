# A differentiable, coupled finite-strain homogenisation framework for magnetorheological elastomer composites (`arXiv:2612.11261`)

- **Cycle:** `#2208` | **Contrib:** `#18874` | **Sweep:** `#20660`
- **Opportunity ID:** `OPP-2026-12-08-20690`
- **Domain:** `Magnetorheological Elastomer Continuum Mechanics (cs.CE)`
- **Python Verifier (`-W error`):** [`verify_mre_cauchy_green_deformation.py`](./verify_mre_cauchy_green_deformation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=bebfa9144f2a118fd8398db6849254f419ce105f270d36e20bdc3e064e4fde20`
- **Lean 4.36.0 Module:** [`lean/MreCauchyGreenDeformation.lean`](./lean/MreCauchyGreenDeformation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies finite-strain right Cauchy-Green determinant law det(F^T F) = (det F)^2 >= 0 and exact magnetic field pullback F^T F^{-T} H = H.

- Verified 3 exact-Q deformation gradients confirming det(C) = J^2 and exact magnetic pullback duality
- Formalized 20 Init-only Lean 4.36.0 theorems including detC_eq_detF_sq, detC_pos, and c12_sq_le_diag_prod (ALL_ZERO_BAD)
