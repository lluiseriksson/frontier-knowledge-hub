# Sweep #423 — Sample Covariance Matrices from Kloosterman Sums (MP Limit): Lean 4 Diagonal Wick+Kurtosis Identity, B_N^2 Cauchy-Schwarz Budget & Exact Z[zeta_p] Kloosterman Moments (`arXiv:2612.01584`)

- **Date (UTC):** 2026-12-02T20:29:28Z
- **Original author(s):** Dandan Jiang, Shuhang Liu & Ping Xi ([arXiv:2612.01584](https://arxiv.org/abs/2612.01584))
- **Contribution:** `contributions/2026-12-02_kloosterman-marcenko-pastur-4th-moment-wick-bn2-budget-and-cyclotomic-lean` (#406)
- **Verification:** Python `0/0/0` (`90e304afa7aac961`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Constructive Lean 4 Formalization (`4/4`, `0 Classical.choice`, `1` axiom-free):** proves the diagonal 4th-moment Wick + excess-kurtosis partition identity (`lem:low_order_moments`), constructive list Cauchy-Schwarz driving the `B_N^2 / (N*sqrt(p_1))` quadratic-form budget (`prop:quadratic_form -> thm:MP`), Chebyshev-`U` recurrences, and a ZERO-AXIOM `5x5` Sato-Tate orthonormality + kurtosis `-1` certificate.
  - **First-Principles Pure-`Z` Cyclotomic `Z[zeta_p]` Kloosterman Audit:** verifies exact `sum K_p(a) = 0`, `sum K_p(a)^2 = p(p-1)`, and `sum K_p(a)^4 = p(2p^2-3p-3)` across `6` primes (`p=5..19`), `9x9` Chebyshev-`U` Sato-Tate orthonormality, `256` disjoint-interval 4th-moment quadruples, and MP Narayana moments `m_1..m_5`.
