# A Local-Global Principle for Integral Diagonal Tensors and Their Finite Copy Complexity (`alphaXiv:2612.integral-diagonal-tensors`)

- **Cycle:** `#2505` | **Contrib:** `#21010` | **Sweep:** `#23181`
- **Opportunity ID:** `OPP-2026-12-09-22707`
- **Domain:** `Integral Diagonal Tensors, Local-Global Principle & Copy Complexity (math.NT, cs.CC, DOI:10.5281/zenodo.24992334)`
- **Python Verifier (`-W error`):** [`verify_integral_diagonal_tensors.py`](./verify_integral_diagonal_tensors.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5922f788c19543ad60d223ac72c3ff20c86adf1277d9736acd0631aacf078525`
- **Lean 4.36.0 Module:** [`lean/IntegralDiagonalTensors.lean`](./lean/IntegralDiagonalTensors.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Example 3.1 all 8 tensor entries D(30,154,273,715)->U_2, Theorem 1.8 local-global obstruction D(a,b)->D(1,ab), and exact DP routing failures beyond k<=250 up to k=360.

- Verified all 8 order-3 integer restriction entries of Example 3.1 (C_1=1 < C^pack_1=2) and Bezout SL_2 d=2 vs d>=3 monomial obstruction of Theorem 1.8
- Reproduced 58-digit (51,35) routing failure and extended exact integer DP beyond k=250, discovering 4 new exact failures at (253,175,t=127), (328,227,t=165), (341,236,t=171), (354,245,t=178)
- Formalized 20 Init-only Lean 4.36.0 theorems including example3_1_entry_000/001/111, threshold_order3_eval, corollary1_3_size_gap, and bezout_d2_entry_11 (ALL_ZERO_BAD)
