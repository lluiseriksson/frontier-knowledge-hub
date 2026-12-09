# A counterexample to a conjecture on the global exponential stability of linear-threshold networks (`arXiv:2612.10134`)

- **Cycle:** `#2681` | **Contrib:** `#21916` | **Sweep:** `#24247`
- **Opportunity ID:** `OPP-2026-12-09-24152`
- **Domain:** `Systems & Control, Linear-Threshold Networks & Dynamical Counterexamples (eess.SY, math.DS, math.OC)`
- **Python Verifier (`-W error`):** [`verify_ltn_stability_counterexample.py`](./verify_ltn_stability_counterexample.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a79742f89105c5a904982bb541f5273190dea775d231bed20750b2f8c5d7f6ff`
- **Lean 4.36.0 Module:** [`lean/LtnStabilityCounterexample.lean`](./lean/LtnStabilityCounterexample.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies det(W) = -404681/4000 != 0, positive P-matrix principal minors of I - W, and exact linear-threshold fixed point W x* + d = x*.

- Verified 3 exact-Q linear algebra checks: det(W) = -404681/4000, all 7 principal minors of I - W > 0, and exact equilibrium W x* + d = x*
- Formalized 20 Init-only Lean 4.36.0 theorems including threshold_clip_in_range, hurwitz_neg_identity_shift, and imw_diag_pos_of_lt_one (ALL_ZERO_BAD)
