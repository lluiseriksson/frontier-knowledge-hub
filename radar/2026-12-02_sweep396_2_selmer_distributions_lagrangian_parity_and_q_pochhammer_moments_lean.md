# Sweep #396 — 2-Selmer Distributions with Extra Endomorphisms: Constructive Lean 4 Proofs of 3-Lagrangian Parity (prop:LagrIntersections) & Universal q-Pochhammer Moment Factoring (`arXiv:2612.02246`)

- **Date (UTC):** 2026-12-02T19:13:44Z
- **Original author(s):** Alex Bartel, Sam Frengley & Adam Morgan ([arXiv:2612.02246](https://arxiv.org/abs/2612.02246))
- **Contribution:** `contributions/2026-12-02_2-selmer-distributions-lagrangian-parity-and-q-pochhammer-moments-lean` (#378)
- **Verification:** Python `0/0/0` (`5d31ef9ccb316a1b`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Constructive Lean 4 Proof of `prop:LagrIntersections` & Exhaustive `27,216`-Triple Finite-Field Audit:** proves `dim(X cap Y) + dim(Y cap Z) + dim(X cap Z) == m (mod 2)` constructively from Grassmann + Lemma 2.2, and exhaustively certifies ALL `6^3 = 216` triples in `F_2^4` (in Lean 4) and ALL `30^3 = 27,000` triples in `F_2^6` (in zero-float Python).
  - **Universal `q`-Pochhammer Injection-Moment Factoring (`thm:main` & `thm:moments`):** proves constructively in Lean 4 for ALL `q >= 2, r <= n` that `injCount q n r * qPoch q (n - r) = q^{r(r-1)/2} * qPoch q n`, unifying both orthogonal (`q^{r(r+1)/2}`) and unitary (`s^{r^2} = q^{r^2/2}`) 2-Selmer moment formulas.
