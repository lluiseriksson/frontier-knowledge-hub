# Sweep #19961 — Semi-random MAX-k-CSP in (2 - eps)^n Time (`arXiv:2612.10895`, Cycle #1954)

- **Date:** 2026-12-08
- **Paper:** *Semi-random MAX-k-CSP in (2 - eps)^n Time*, `arXiv:2612.10895` (`Computational Complexity (cs.CC)`)
- **Contribution:** [#18465 — `contributions/2026-12-08_semirandom_max_kcsp_subexp/NOTE.md`](../contributions/2026-12-08_semirandom_max_kcsp_subexp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19991` | **Verifier SHA-256:** `5feb7813c8ae3b254c1d5a1da240c40f9bb439d24640c0703d048fc3177333ca`
- **Verification:** **CLEAN PASS** — `python -W error verify_semirandom_max_kcsp_subexp.py` -> `CHECKS=222`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SemirandomMaxKcspSubexp.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 222 exact-Q literal-sign ensemble discrete derivatives (0 mean, >= 2^{1-k} nonzero rate) and splitter floor |T_a| >= n - ((2k+a)/a)|R|
- Formalized 20 Init-only Lean 4.36.0 theorems including discDeriv_pair_sum_zero, one_clause_prob_denom_le, and splitter_good_floor_scaled (ALL_ZERO_BAD)
