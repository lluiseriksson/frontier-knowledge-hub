# MBAnalytica: Analytic Evaluation of Mellin-Barnes Integrals (`arXiv:2612.10555`)

- **Cycle:** `#2539` | **Contrib:** `#21429` | **Sweep:** `#23660`
- **Opportunity ID:** `OPP-2026-12-09-23565`
- **Domain:** `Feynman Integrals, Mellin-Barnes Contours, Euler Beta & Multiple Polylogarithms (hep-ph, math-ph)`
- **Python Verifier (`-W error`):** [`verify_mellin_barnes_euler_mpl.py`](./verify_mellin_barnes_euler_mpl.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=68b9162e7c2830768f82dd17d4006370c5781885ce05a57dbab9259c0062bb16`
- **Lean 4.36.0 Module:** [`lean/MellinBarnesEulerMpl.lean`](./lean/MellinBarnesEulerMpl.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Gamma balance condition sum a_i e_{im} = sum b_j g_{jm}, exact Euler Beta Pascal recursion B(a+1,b)+B(a,b+1)=B(a,b), and MPL weight reduction.

- Verified 3 exact-Q Mellin-Barnes Gamma balance, 6x6 Euler Beta Pascal recursion grid, and MPL weight drop checks
- Formalized 20 Init-only Lean 4.36.0 theorems including gamma_balance_symm, mb_contour_shift_gap, and hypergeo_param_balance (ALL_ZERO_BAD)
