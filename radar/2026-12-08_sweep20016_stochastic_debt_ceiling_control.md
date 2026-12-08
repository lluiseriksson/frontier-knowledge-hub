# Sweep #20016 — Public debt and growth in Senegal: threshold econometrics and an optimal debt ceiling from stochastic singular control (`arXiv:2612.11586`, Cycle #2009)

- **Date:** 2026-12-08
- **Paper:** *Public debt and growth in Senegal: threshold econometrics and an optimal debt ceiling from stochastic singular control*, `arXiv:2612.11586` (`Stochastic Singular Control & Econometrics (math.NA)`)
- **Contribution:** [#18520 — `contributions/2026-12-08_stochastic_debt_ceiling_control/NOTE.md`](../contributions/2026-12-08_stochastic_debt_ceiling_control/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20046` | **Verifier SHA-256:** `569ad3914e136ec319da7af9d99ad7775ac1b70bb276ac223fcc1cf2845eabac`
- **Verification:** **CLEAN PASS** — `python -W error verify_stochastic_debt_ceiling_control.py` -> `CHECKS=12`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true StochasticDebtCeilingControl.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 12 exact-Q HJB characteristic polynomials, Vieta root products -2 rho/sigma^2, steady-state primary surpluses, and LSTR symmetry G(u)+G(-u)=1
- Formalized 20 Init-only Lean 4.36.0 theorems including hjbChar2_at_two, kMargin_pos_implies_q2_neg, and debtDrift_steady_zero (ALL_ZERO_BAD)
