# Sweep #413 — Fifth-Power Lower Bounds for Products of Bounded-Degree Polynomials Over Prime Fields: Lean 4 Exponent Dominance, {-1,+1} Reduction & Exhaustive F_3 vs MOD_5 Cert (`arXiv:2612.00841`)

- **Date (UTC):** 2026-12-02T19:50:51Z
- **Original author(s):** Bin Fu & Yunhui Fu ([arXiv:2612.00841](https://arxiv.org/abs/2612.00841))
- **Contribution:** `contributions/2026-12-02_fifth-power-poly-bounds-prime-fields-exponent-and-f3-mod5-lean` (#396)
- **Verification:** Python `0/0/0` (`26ec66f17074d56a`), Lean 4.36.0 `3/3` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Constructive Lean 4 Formalization (`3/3`, `0 Classical.choice`, `1` axiom-free):** proves `5d/(d+1) < 5` with exact gap `5/(d+1)` for every `d >= 4` (`thm:direct` vs `thm:all`), proves `{-1, +1}` multilinear power reduction (`x^2 = 1 => x^{2k}=1, x^{2k+1}=x`), and exhaustively certifies with ZERO axioms across all `243` linear `F_3`-polynomials on `{0,1}^4` strict `<= 15/16` separation from `MOD_5`.
  - **Exhaustive Finite-Field Audit:** classifies all `2187` degree-`<=2` `F_3`-polynomials on `{-1,+1}^3` (`86` nonvanishing) and all `729` linear `F_3`-polynomials on `{0,1}^5` vs `MOD_5` (max agreement `30/32`).
