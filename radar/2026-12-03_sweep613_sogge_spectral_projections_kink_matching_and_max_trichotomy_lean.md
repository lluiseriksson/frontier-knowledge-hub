# Sweep #613 — Sharp Logarithmic Improvements for Spectral Projections: Constructive Lean 4 Sogge Critical Kink Match at q_c = 2(n+1)/(n-1), Pointwise-Maximum Trichotomy & Dimension Monotonicity (`arXiv:2612.01971`)

- **Date (UTC):** 2026-12-03T03:40:21Z
- **Original author(s):** Cheng Zhang ([arXiv:2612.01971](https://arxiv.org/abs/2612.01971))
- **Contribution:** `contributions/2026-12-03_sogge-spectral-projections-kink-matching-and-max-trichotomy-lean` (#597)
- **Verification:** Python `0/0/0` (`8266ca0d2fdaa601`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Sogge Critical Kink Match & Pointwise-Maximum Trichotomy (Lean 4 `3/3`, `0 Classical.choice`):** proves both branches match at `q_c = 2(n+1)/(n-1)`, exact branch-difference factorization `sigma = max(sigma_hi, sigma_lo)`, and dimension monotonicity for all `n >= 2`.
  - **133-Check Sogge Exponent Audit (`0/0/0`):** verifies exact kinks (`q_c(2)=6`, `q_c(3)=4`, `q_c(4)=10/3`) and branch trichotomy across `n = 2..20`.
