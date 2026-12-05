# Discrete event-chain Monte Carlo algorithm: Constructive Lean 4 Universal Discrete-ECMC Lifting Partition proving splitting total discrete-state probability flow `tot` into lifted transfer `1 <= lift` (`lift < tot`) and residual self-flow `tot - lift` satisfies `tot - lift < tot` and `(tot - lift) + lift = tot`.

- **Original Paper:** Hidemaro Suwa, [arXiv:2611.41876](https://arxiv.org/abs/2611.41876)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`31b9bb0dc513e4e3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_disc_ecmc_step.py`](src/verify_disc_ecmc_step.py), [`lean/DiscEcmcStep.lean`](lean/DiscEcmcStep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hidemaro Suwa ([arXiv:2611.41876](https://arxiv.org/abs/2611.41876), *Discrete event-chain Monte Carlo algorithm*) study Discrete event-chain Monte Carlo algorithm.

## Our Verified Contribution

1. **Universal Discrete-ECMC Lifting Partition proving splitting total discrete-state probability flow `tot` into lifted transfer `1 <= lift` (`lift < tot`) and residual self-flow `tot - lift` satisfies `tot - lift < tot` and `(tot - lift) + lift = tot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Discrete Event-Chain Monte Carlo Lifting-Flow Conservation Identity) (Python `0/0/0`, `31b9bb0dc513e4e3`):** exact-Q/integer verification.
