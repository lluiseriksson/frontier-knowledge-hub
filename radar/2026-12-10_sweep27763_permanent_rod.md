# Sweep #27763 — The Permanent as a Sum of Read-Once Determinants (`arXiv:2612.09083`, Cycle #3082)

- **Date:** 2026-12-10
- **Paper:** *The Permanent as a Sum of Read-Once Determinants*, `arXiv:2612.09083` (`Computational Complexity (cs.CC)`)
- **Contribution:** [#24972 — `contributions/2026-12-10_permanent_rod/NOTE.md`](../contributions/2026-12-10_permanent_rod/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27668` | **Verifier SHA-256:** `2167c39e28a54c4685e46ff7bb496aa392ac63444ff02fb9bbbaa637ddcbd8e1`
- **Verification:** **CLEAN PASS** — `python -W error verify_permanent_rod.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PermanentReadOnceDet.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q algebraic complexity suites confirming Ryser identity against m! permutation sums, char-2 collapse per - det = 2*odd, and rank ratio bounds 2^(br)/B(br,r)
- Formalized 20 Init-only Lean 4.36.0 theorems including ryser_two_by_two_identity, perm_minus_det_twice_odd, and rank_subadditivity_rod_bound (ALL_ZERO_BAD)
