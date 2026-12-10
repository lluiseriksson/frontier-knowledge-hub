# Sweep #26789 — TriBet: Relative E-values for Online Machine-generated Text Detection (`arXiv:2612.09335`, Cycle #2998)

- **Date:** 2026-12-10
- **Paper:** *TriBet: Relative E-values for Online Machine-generated Text Detection*, `arXiv:2612.09335` (`Online Learning, AI & Sequential Testing (cs.LG; cs.AI; stat.ML)`)
- **Contribution:** [#24143 — `contributions/2026-12-10_tribet_e_values/NOTE.md`](../contributions/2026-12-10_tribet_e_values/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26694` | **Verifier SHA-256:** `1ae72c130c28a4227a2127dd7490bb0e0f281e785d8ddb9a2dafe941b718788a`
- **Verification:** **CLEAN PASS** — `python -W error verify_tribet_evalues.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TriBetEValues.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering bounded sequential wealth betting, Vovk half-calibrator values, and permutation-invariant shift statistics
- Formalized 20 Init-only Lean 4.36.0 theorems including betting_factor_nonneg, wealth_monotone_payoff, and perm_sum_three_cyc (ALL_ZERO_BAD)
