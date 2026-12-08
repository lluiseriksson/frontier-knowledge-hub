# Cycle #2009 — Stochastic Singular-Control Debt Ceiling & Characteristic Root Bound (`arXiv:2612.11586`)

- **Paper:** Madiop Gueye, Cheikh Tidiane Ndiaye, Babacar Mbaye Ndiaye, *Public debt and growth in Senegal: threshold econometrics and an optimal debt ceiling from stochastic singular control*, [`arXiv:2612.11586`](https://arxiv.org/abs/2612.11586) (`math.NA`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_stochastic_debt_ceiling_control.py`](./verify_stochastic_debt_ceiling_control.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/StochasticDebtCeilingControl.lean`](./lean/StochasticDebtCeilingControl.lean)

## Verified Core Results
1. **Characteristic HJB Quadratic Root Bound `m_1 > 2` (`prop:1`, `eq:J`):** For $Q(m) = \frac{1}{2}\sigma^2 m(m-1) + \mu m - \rho$ under well-posedness $K = \rho - 2\mu - \sigma^2 > 0$ ($\sigma^2, \rho > 0$), $Q(0) = -\rho < 0$, $Q(2) = \sigma^2 + 2\mu - \rho = -K < 0$, while $\lim_{m\to\infty} Q(m) = +\infty$, certifying that the unique positive root strictly exceeds $2$ ($m_1 > 2$) with exact Vieta product $m_1 m_2 = -2\rho/\sigma^2 < 0$ and discriminant $\Delta = (\mu - \tfrac{1}{2}\sigma^2)^2 + 2\sigma^2 \rho > 0$.
2. **Smooth-Transition Regression & Deterministic Debt Law (`eq:lstr`, `eq:det`):** Logistic weight $G(s) \in (0, 1)$ duality $G(-u) = 1 - G(u)$, deterministic accumulation $\mathrm{d}X_t = [(r-g)X_t - s_t]\,\mathrm{d}t$ stationarity condition $s^* = (r-g)X^*$, and revealed marginal adjustment-cost nonnegativity.
