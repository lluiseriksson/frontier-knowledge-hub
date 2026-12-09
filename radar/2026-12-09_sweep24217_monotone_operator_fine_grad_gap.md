# Sweep #24217 — Accelerated Second-Order Methods for Monotone Equations under Higher-Order Smoothness (`arXiv:2612.10213`, Cycle #2651)

- **Date:** 2026-12-09
- **Paper:** *Accelerated Second-Order Methods for Monotone Equations under Higher-Order Smoothness*, `arXiv:2612.10213` (`Optimization and Control, Monotone Equations (math.OC)`)
- **Contribution:** [#21886 — `contributions/2026-12-09_monotone_operator_fine_grad_gap/NOTE.md`](../contributions/2026-12-09_monotone_operator_fine_grad_gap/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24122` | **Verifier SHA-256:** `d184bf27cbd5f7167385973bbc58dd103c945c511449e47139eb7cf927b6c42c`
- **Verification:** **CLEAN PASS** — `python -W error verify_monotone_operator_fine_grad_gap.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MonotoneOperatorFineGradGap.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q saddle-point bilinear skew cancellation, contractive operator Minty coercivity (2/5)||dz||^2, and Gap_X lower bound checks
- Formalized 20 Init-only Lean 4.36.0 theorems including saddle_skew_cancel, minty_nonexpansive_nonneg, and bilinear_skew_dot (ALL_ZERO_BAD)
