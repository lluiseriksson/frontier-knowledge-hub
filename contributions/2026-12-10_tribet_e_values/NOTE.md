# TriBet: Relative E-values for Online Machine-generated Text Detection (`arXiv:2612.09335`)

- **Cycle:** `#2998` | **Contrib:** `#24143` | **Sweep:** `#26789`
- **Opportunity ID:** `OPP-2026-12-10-26694`
- **Domain:** `Online Learning, AI & Sequential Testing (cs.LG; cs.AI; stat.ML)`
- **Python Verifier (`-W error`):** [`verify_tribet_evalues.py`](./verify_tribet_evalues.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1ae72c130c28a4227a2127dd7490bb0e0f281e785d8ddb9a2dafe941b718788a`
- **Lean 4.36.0 Module:** [`TriBetEValues.lean`](./TriBetEValues.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies online wealth process nonnegativity W_t = W_{t-1}*(1 + lam*(f - eps)) >= 0 eq:ons_wealth, Vovk-Wang calibrator 4*e^2*p = 1 on dyadic square p-values lem:vovk_valid, and symmetric shift permutation invariance lem:perm_invariance.

- Verified 3 exact-Q suites covering bounded sequential wealth betting, Vovk half-calibrator values, and permutation-invariant shift statistics
- Formalized 20 Init-only Lean 4.36.0 theorems including betting_factor_nonneg, wealth_monotone_payoff, and perm_sum_three_cyc (ALL_ZERO_BAD)
