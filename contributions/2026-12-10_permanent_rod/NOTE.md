# The Permanent as a Sum of Read-Once Determinants (`arXiv:2612.09083`)

- **Cycle:** `#3082` | **Contrib:** `#24972` | **Sweep:** `#27763`
- **Opportunity ID:** `OPP-2026-12-10-27668`
- **Domain:** `Computational Complexity (cs.CC)`
- **Python Verifier (`-W error`):** [`verify_permanent_rod.py`](./verify_permanent_rod.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2167c39e28a54c4685e46ff7bb496aa392ac63444ff02fb9bbbaa637ddcbd8e1`
- **Lean 4.36.0 Module:** [`PermanentReadOnceDet.lean`](./PermanentReadOnceDet.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Ryser permanent eq:ryser over Q for 3x3 and 4x4 matrices, mod-2 permanent-determinant equivalence thm:permanent, and partial-derivative rank lower bound B(s,d) lem:rank/eq:count.

- Verified 3 exact-Q algebraic complexity suites confirming Ryser identity against m! permutation sums, char-2 collapse per - det = 2*odd, and rank ratio bounds 2^(br)/B(br,r)
- Formalized 20 Init-only Lean 4.36.0 theorems including ryser_two_by_two_identity, perm_minus_det_twice_odd, and rank_subadditivity_rod_bound (ALL_ZERO_BAD)
