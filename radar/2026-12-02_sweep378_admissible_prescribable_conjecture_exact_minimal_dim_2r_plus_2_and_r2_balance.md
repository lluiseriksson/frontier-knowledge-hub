# Sweep #378 — The Admissible-Prescribable Conjecture: Exact Minimal-Dimension Theorem d >= 2r+2 for Regime (ii.b), Structural r=2 Balance & Line-282 Proof (`arXiv:2612.02152`)

- **Date (UTC):** 2026-12-02T17:49:41Z
- **Original author(s):** Pavle V. M. Blagojević, Florian Frick & Nikola Sadovek ([arXiv:2612.02152](https://arxiv.org/abs/2612.02152))
- **Contribution:** `contributions/2026-12-02_admissible-prescribable-conjecture-exact-minimal-dim-2r-plus-2-and-r2-balance` (#360)
- **Verification:** Python `0/0/0` (`707b01a254c59ac0`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **OUR Exact Minimal-Dimension Theorem for Regime `(ii.b)` (`d >= 2r + 2` for all `r >= 3`):** proves constructively that for `d <= 2r + 1` EVERY `(ii.b)` tuple is already balanced (`d_r <= d_1 + 1`), while at `d = 2r + 2` the canonical tuple `(2r-2, 2r, ..., 2r)` witnesses an unbalanced prime-power counterexample (`r=3 -> d=8 (4,6,6)`, `r=4 -> d=10 (6,8,8,8)`, `r=5 -> d=12 (8,10,10,10,10)`).
  - **Structural `r = 2` Balance Theorem:** proves for EVERY `d` that every admissible pair `(d_1, d_2)` has an admissible balanced replacement, explaining why unbalanced prime-power counterexamples require `r >= 3`.
  - **Line-282 Exact Proof & Clarification:** proves `(1) + (ii.a) <=> d >= 3r <=> (rd - 3)/(r + 1) <= d - 3` and gives zero-axiom witness `(r=3, d=6, (4,4,4))` showing admissibility alone does not force `(rd-3)/(r+1) <= d-3`.
