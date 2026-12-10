# Sweep #27804 — Rank Inequalities for Odd Strongly Unimodal Sequences (`arXiv:2612.08996`, Cycle #3123)

- **Date:** 2026-12-10
- **Paper:** *Rank Inequalities for Odd Strongly Unimodal Sequences*, `arXiv:2612.08996` (`Combinatorics (math.CO)`)
- **Contribution:** [#25013 — `contributions/2026-12-10_odd_strongly_unimodal/NOTE.md`](../contributions/2026-12-10_odd_strongly_unimodal/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27709` | **Verifier SHA-256:** `72df20810691321669ab648f5a7101da38a5ed758206355585c6d357557e6bda`
- **Verification:** **CLEAN PASS** — `python -W error verify_odd_strongly_unimodal.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OddStronglyUnimodal.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact enumerative-combinatorial suites up to weight n=30 confirming parity vanishing, rank-symmetry, ou*(m,n) > ou*(m+2,n), ou*(m+1,n+1) <= ou*(m,n), and mod-3 congruence index
- Formalized 20 Init-only Lean 4.36.0 theorems including mod_three_coprime_one, mod_three_coprime_two, and odd_rank_opposite_parity_sum (ALL_ZERO_BAD)
