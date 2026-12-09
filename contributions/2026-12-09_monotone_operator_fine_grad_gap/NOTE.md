# Accelerated Second-Order Methods for Monotone Equations under Higher-Order Smoothness (`arXiv:2612.10213`)

- **Cycle:** `#2651` | **Contrib:** `#21886` | **Sweep:** `#24217`
- **Opportunity ID:** `OPP-2026-12-09-24122`
- **Domain:** `Optimization and Control, Monotone Equations (math.OC)`
- **Python Verifier (`-W error`):** [`verify_monotone_operator_fine_grad_gap.py`](./verify_monotone_operator_fine_grad_gap.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d184bf27cbd5f7167385973bbc58dd103c945c511449e47139eb7cf927b6c42c`
- **Lean 4.36.0 Module:** [`lean/MonotoneOperatorFineGradGap.lean`](./lean/MonotoneOperatorFineGradGap.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies saddle-point skew cancellation <A(u)-A(v), u-v> = mu_f||dt||^2 + mu_g||dp||^2 >= 0 and Minty nonexpansive fixed-point coercivity.

- Verified 3 exact-Q saddle-point bilinear skew cancellation, contractive operator Minty coercivity (2/5)||dz||^2, and Gap_X lower bound checks
- Formalized 20 Init-only Lean 4.36.0 theorems including saddle_skew_cancel, minty_nonexpansive_nonneg, and bilinear_skew_dot (ALL_ZERO_BAD)
