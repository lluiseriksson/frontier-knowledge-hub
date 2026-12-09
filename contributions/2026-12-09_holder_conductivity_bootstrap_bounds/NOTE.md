# Boundary measurements and unique continuation for scalar Holder conductivities (`arXiv:2612.10207`)

- **Cycle:** `#2654` | **Contrib:** `#21889` | **Sweep:** `#24220`
- **Opportunity ID:** `OPP-2026-12-09-24125`
- **Domain:** `Analysis of PDEs, Unique Continuation & Inverse Conductivities (math.AP)`
- **Python Verifier (`-W error`):** [`verify_holder_conductivity_bootstrap_bounds.py`](./verify_holder_conductivity_bootstrap_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=544e75548836e3bb2f123adf37f86ef35f6e891fd74b696caf0566363547d187`
- **Lean 4.36.0 Module:** [`lean/HolderConductivityBootstrapBounds.lean`](./lean/HolderConductivityBootstrapBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Holder threshold 3/4 < 13/17 < alpha_* = (37 - 2*sqrt(134))/17 < 14/17 < 1, gain p = 4*alpha - 3 > 0, and Alessandrini comparison gap.

- Verified 3 exact-Q quadratic bracket 13/17 < alpha_* < 14/17 (529 < 536 < 576), regularity gain p = 4*alpha - 3 > 0, and Alessandrini energy gap checks
- Formalized 20 Init-only Lean 4.36.0 theorems including boot_poly_sign_at_brackets, reg_gain_pos_above_three_quarters, and aless_exact_gap_identity (ALL_ZERO_BAD)
