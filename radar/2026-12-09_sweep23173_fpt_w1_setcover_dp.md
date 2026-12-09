# Sweep #23173 — On Problems Exactly as Hard as FPT = W[1] (`arXiv:2612.10657`, Cycle #2497)

- **Date:** 2026-12-09
- **Paper:** *On Problems Exactly as Hard as FPT = W[1]*, `arXiv:2612.10657` (`Parameterized Complexity FPT=W[1] & Set-Cover Walk DP (cs.CC, cs.DS)`)
- **Contribution:** [#21002 — `contributions/2026-12-09_fpt_w1_setcover_dp/NOTE.md`](../contributions/2026-12-09_fpt_w1_setcover_dp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22699` | **Verifier SHA-256:** `c5cf0f37a49914927bfb5a78f079c26aad821d756672e8d126d3af998582ad2f`
- **Verification:** **CLEAN PASS** — `python -W error verify_fpt_w1_setcover_dp.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FptW1SetcoverDp.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q walk DP recurrence, hash collision Bernoulli lower bound, and set-cover multilinear polynomial bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including tree_join_ge_nbr, hash_bernoulli_step, and multilinear_prod_ge_one (ALL_ZERO_BAD)
