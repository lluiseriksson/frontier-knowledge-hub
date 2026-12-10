# Rank Inequalities for Odd Strongly Unimodal Sequences (`arXiv:2612.08996`)

- **Cycle:** `#3123` | **Contrib:** `#25013` | **Sweep:** `#27804`
- **Opportunity ID:** `OPP-2026-12-10-27709`
- **Domain:** `Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_odd_strongly_unimodal.py`](./verify_odd_strongly_unimodal.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=72df20810691321669ab648f5a7101da38a5ed758206355585c6d357557e6bda`
- **Lean 4.36.0 Module:** [`OddStronglyUnimodal.lean`](./OddStronglyUnimodal.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact parity vanishing ou*(m, n) = 0 for m == n (mod 2) thm-oddunitosmn, rank-2 strict inequality & diagonal monotonicity thm-zhou/eq-main-ineq, and 3 | (2*ell^2 + 1).

- Verified 3 exact enumerative-combinatorial suites up to weight n=30 confirming parity vanishing, rank-symmetry, ou*(m,n) > ou*(m+2,n), ou*(m+1,n+1) <= ou*(m,n), and mod-3 congruence index
- Formalized 20 Init-only Lean 4.36.0 theorems including mod_three_coprime_one, mod_three_coprime_two, and odd_rank_opposite_parity_sum (ALL_ZERO_BAD)
