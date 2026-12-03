# Sweep #576 — Cox Rings of Kontsevich Spaces of Rational Quartics: Constructive Lean 4 Dimension Formula dim M_{0,0}(P^r, 4) = 5r + 1 & Finitely-Generated Monoid Cone Closure (`arXiv:2612.02266`)

- **Date (UTC):** 2026-12-03T02:44:32Z
- **Original author(s):** Alex Massarenti ([arXiv:2612.02266](https://arxiv.org/abs/2612.02266))
- **Contribution:** `contributions/2026-12-03_kontsevich-rational-quartics-dim-and-cox-cone-closure-lean` (#560)
- **Verification:** Python `0/0/0` (`77bf3bebff1ee37a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Kontsevich Quartic Dimension `5r+1` & Finitely-Generated Cone Closure (Lean 4 `2/2`, `0 Classical.choice`):** proves `dim M̄_{0,0}(ℙ^r, 4) = 5r+1`, anticanonical degree step `r+1`, and submonoid/`ℕ`-ray closure of any finitely-generated monoid cone.
  - **476-Check Kontsevich & Effective-Cone Audit (`0/0/0`):** verifies 200 `(r,d)` dimensions, 20 quartics, and 256 cone-closure pairs.
