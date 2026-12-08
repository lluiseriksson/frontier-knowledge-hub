# Public debt and growth in Senegal: threshold econometrics and an optimal debt ceiling from stochastic singular control (`arXiv:2612.11586`)

- **Cycle:** `#2009` | **Contrib:** `#18520` | **Sweep:** `#20016`
- **Opportunity ID:** `OPP-2026-12-08-20046`
- **Domain:** `Stochastic Singular Control & Econometrics (math.NA)`
- **Python Verifier (`-W error`):** [`verify_stochastic_debt_ceiling_control.py`](./verify_stochastic_debt_ceiling_control.py) — `CHECKS=12`, `OVERALL: ALL PASS`, `CERT_SHA256=569ad3914e136ec319da7af9d99ad7775ac1b70bb276ac223fcc1cf2845eabac`
- **Lean 4.36.0 Module:** [`lean/StochasticDebtCeilingControl.lean`](./lean/StochasticDebtCeilingControl.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Certifies HJB characteristic root bound m_1 > 2 from Q(2) = -K < 0, positive discriminant (mu - sigma^2/2)^2 + 2 sigma^2 rho > 0, and LSTR logistic duality.

- Verified 12 exact-Q HJB characteristic polynomials, Vieta root products -2 rho/sigma^2, steady-state primary surpluses, and LSTR symmetry G(u)+G(-u)=1
- Formalized 20 Init-only Lean 4.36.0 theorems including hjbChar2_at_two, kMargin_pos_implies_q2_neg, and debtDrift_steady_zero (ALL_ZERO_BAD)
