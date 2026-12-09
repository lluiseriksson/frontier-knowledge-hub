# Possible Omega-Omega-like dibaryons with heavy quarks (`arXiv:2612.10358`)

- **Cycle:** `#2605` | **Contrib:** `#21495` | **Sweep:** `#23726`
- **Opportunity ID:** `OPP-2026-12-09-23631`
- **Domain:** `High Energy & Nuclear Quark Models (hep-ph, nucl-th)`
- **Python Verifier (`-W error`):** [`verify_heavy_dibaryon_color_model.py`](./verify_heavy_dibaryon_color_model.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c4b1e48508b9afef6863fa46ad68f211250be0c129d4ed110168726af9849191`
- **Lean 4.36.0 Module:** [`lean/HeavyDibaryonColorModel.lean`](./lean/HeavyDibaryonColorModel.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Lagrange center-of-mass kinetic residual nonnegativity T_sum - T_c >= 0, color-singlet Casimir pair sum -16, and Yukawa cutoff positivity.

- Verified 3 exact-Q internal kinetic CM subtraction (11/4), 3-quark/6-quark color singlet Casimir pair sums (-8, -16), and confinement potential checks
- Formalized 20 Init-only Lean 4.36.0 theorems including kinetic_cm_lagrange_identity, kinetic_cm_residual_nonneg, and yukawa_cutoff_denom_pos (ALL_ZERO_BAD)
