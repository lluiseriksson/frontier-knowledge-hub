# Sweep #28304 — First-to-Repeat Sampling (F2R): Adaptive Majority Voting at a Fraction of the Cost (`arXiv:2612.08857`, Cycle #3178)

- **Date:** 2026-12-10
- **Paper:** *First-to-Repeat Sampling (F2R): Adaptive Majority Voting at a Fraction of the Cost*, `arXiv:2612.08857` (`Artificial Intelligence (cs.AI)`)
- **Contribution:** [#25433 — `contributions/2026-12-10_first_to_repeat_sampling/NOTE.md`](../contributions/2026-12-10_first_to_repeat_sampling/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28209` | **Verifier SHA-256:** `2a17a427dd47b050df5c9d345067b89c954e4a0adce847fc66452a4bc519c469`
- **Verification:** **CLEAN PASS** — `python -W error verify_first_to_repeat_sampling.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FirstToRepeatSampling.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q adaptive sampling suites confirming beta(u) + beta(1 - u) = 1, cleared (3 - P_2)^2*P_2 <= 4 binary stopping bound, and majority union lower threshold 11/16
- Formalized 20 Init-only Lean 4.36.0 theorems including binomial_three_ge_two_formula, two_cand_expected_stop, and geometric_tail_unit_complement (ALL_ZERO_BAD)
