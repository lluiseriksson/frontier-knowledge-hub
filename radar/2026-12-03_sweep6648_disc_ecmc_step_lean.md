# Sweep #6648 — Discrete event-chain Monte Carlo algorithm: Constructive Lean 4 Universal Discrete-ECMC Lifting Partition proving splitting total discrete-state probability flow `tot` into lifted transfer `1 <= lift` (`lift < tot`) and residual self-flow `tot - lift` satisfies `tot - lift < tot` and `(tot - lift) + lift = tot`. (`arXiv:2611.41876`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Hidemaro Suwa ([arXiv:2611.41876](https://arxiv.org/abs/2611.41876))
- **Contribution:** `contributions/2026-12-04_disc-ecmc-step-lean` (#6387)
- **Verification:** Python `0/0/0` (`31b9bb0dc513e4e3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Discrete-ECMC Lifting Partition proving splitting total discrete-state probability flow `tot` into lifted transfer `1 <= lift` (`lift < tot`) and residual self-flow `tot - lift` satisfies `tot - lift < tot` and `(tot - lift) + lift = tot`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Discrete Event-Chain Monte Carlo Lifting-Flow Conservation Identity) (`0/0/0`):** exact arithmetic audit (`31b9bb0dc513e4e3`).
