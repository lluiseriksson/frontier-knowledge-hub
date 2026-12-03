# Sweep #635 — Proof of the Korchmaros-Torres Conjecture on Maximal Curves: Constructive Lean 4 Hermitian Hasse-Weil Identity, Fuhrmann-Torres Gap & Excluded-Endpoint Factorization (`arXiv:2612.02651`)

- **Date (UTC):** 2026-12-03T04:38:56Z
- **Original author(s):** Saeed Tafazolian ([arXiv:2612.02651](https://arxiv.org/abs/2612.02651))
- **Contribution:** `contributions/2026-12-03_korchmaros-torres-maximal-curves-hermitian-and-gap-factorization-lean` (#619)
- **Verification:** Python `0/0/0` (`0dc865bc277f2d48`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Hermitian Hasse-Weil Identity, Fuhrmann-Torres Gap & Tafazolian Endpoint Factorization (Lean 4 `3/3`, `0 Classical.choice`):** proves `q^2 + 1 + 2*g_H*q = q^3 + 1`, `(q - 1)^2 < 2*q*(q - 1)`, and `4*q*(q - 1) - (q^2 - 2q + 5) = (q + 1)*(3q - 5) > 0` for all `q >= 2`.
  - **Castelnuovo `c_0(q + 1, r)` & Excluded-Genus Audit (`0/0/0`):** verifies 18 prime powers, 89 Castelnuovo bounds (`r = 3..8`), and 12 Tafazolian excluded-interval widths.
