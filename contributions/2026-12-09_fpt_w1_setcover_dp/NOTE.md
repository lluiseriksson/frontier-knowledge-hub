# On Problems Exactly as Hard as FPT = W[1] (`arXiv:2612.10657`)

- **Cycle:** `#2497` | **Contrib:** `#21002` | **Sweep:** `#23173`
- **Opportunity ID:** `OPP-2026-12-09-22699`
- **Domain:** `Parameterized Complexity FPT=W[1] & Set-Cover Walk DP (cs.CC, cs.DS)`
- **Python Verifier (`-W error`):** [`verify_fpt_w1_setcover_dp.py`](./verify_fpt_w1_setcover_dp.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c5cf0f37a49914927bfb5a78f079c26aad821d756672e8d126d3af998582ad2f`
- **Lean 4.36.0 Module:** [`lean/FptW1SetcoverDp.lean`](./lean/FptW1SetcoverDp.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies weighted K_3 walk DP recurrence P_{3}=84, hash non-collision Bernoulli lower bound 1 - s*(s-1)/(4*r*k), and monotone set-cover multilinear polynomial.

- Verified 3 exact-Q walk DP recurrence, hash collision Bernoulli lower bound, and set-cover multilinear polynomial bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including tree_join_ge_nbr, hash_bernoulli_step, and multilinear_prod_ge_one (ALL_ZERO_BAD)
