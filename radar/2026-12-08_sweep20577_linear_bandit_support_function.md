# Sweep #20577 — Optimal-Value Estimation in Linear Bandits: Geometry, Randomization, and Adaptivity (`arXiv:2612.11476`, Cycle #2125)

- **Date:** 2026-12-08
- **Paper:** *Optimal-Value Estimation in Linear Bandits: Geometry, Randomization, and Adaptivity*, `arXiv:2612.11476` (`Linear Bandits & Convex Support Geometry (cs.LG, stat.ML)`)
- **Contribution:** [#18791 — `contributions/2026-12-08_linear_bandit_support_function/NOTE.md`](../contributions/2026-12-08_linear_bandit_support_function/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20607` | **Verifier SHA-256:** `aa3bd306abe154b5adb3ff17a8f396eaac7c167af046e55713820d57b57d36a9`
- **Verification:** **CLEAN PASS** — `python -W error verify_linear_bandit_support_function.py` -> `CHECKS=4`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LinearBanditSupportFunction.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 4 exact-Q hypercube [-1, 1]^3 support evaluations and equioscillation error bound 1/8 on [-1, 1]
- Formalized 20 Init-only Lean 4.36.0 theorems including sup2_subadd, absVal_eq_sup2, and cheb2Gap8_pos (ALL_ZERO_BAD)
