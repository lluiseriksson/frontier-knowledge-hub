# Sweep #615 — The Saxl Conjecture for Staircase Partitions: Constructive Lean 4 Triangular Size, Self-Conjugacy, Odd Hook Lengths & Kronecker Conjugate Symmetry (`arXiv:2612.02906`)

- **Date (UTC):** 2026-12-03T03:40:21Z
- **Original author(s):** Zachary Slonim ([arXiv:2612.02906](https://arxiv.org/abs/2612.02906))
- **Contribution:** `contributions/2026-12-03_saxl-conjecture-staircase-odd-hooks-and-kronecker-symmetry-lean` (#599)
- **Verification:** Python `0/0/0` (`07b4de9f52e2f78d`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Staircase Self-Conjugacy, Odd Hook Formula & Kronecker Conjugate Symmetry (Lean 4 `3/3`, `0 Classical.choice`):** proves `2*|rho_m| = m(m+1)`, `h(i,j) = 2(m-1-i-j)+1` (always odd), and `g(rho, rho, lam') = g(rho, rho, lam)`.
  - **Exact `S_1, S_3, S_6` Murnaghan-Nakayama Kronecker Audit (`0/0/0`):** verifies `g(rho_m, rho_m, lam) >= 1` for ALL partitions of `1, 3, 6` and staircase hook lengths through `m = 12`.
