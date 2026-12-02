# Sweep #463 — Ozone Groups & Gorenstein Rings of Type B_2 Quantized Algebras: Pfaffian Determinant, Nakayama Triviality & 4-Quadrant Independence in Lean 4 (`arXiv:2612.02070`)

- **Date (UTC):** 2026-12-02T22:32:00Z
- **Original author(s):** James Gómez & Helbert Venegas ([arXiv:2612.02070](https://arxiv.org/abs/2612.02070))
- **Contribution:** `contributions/2026-12-02_ozone-b2-commutation-pfaffian-nakayama-and-gorenstein-quadrants-lean` (#446)
- **Verification:** Python `0/0/0` (`76d23fb416e6a6c4`), Lean 4.36.0 `7/7` (`0 Classical.choice`, `2` axiom-free)
- **Key verified results:**
  - **Exact `eq:H` Pfaffian Determinant, Nakayama Consistency & 4-Quadrant Independence (Lean 4 `7/7`, `0 Classical.choice`, `2` axiom-free):** proves `H` skew-orthogonality, `H*(0,0,-1,-1)^T = -P^T*(4t_0,-3t_0)^T`, `det(H) = (2t_0(t_0-2b))^2`, `CY => both Gorenstein` (zero-axiom), `odd n => (Oz_ASGor <=> N=1)`, and zero-axiom `thm:B`(3) quadrant witnesses `(3,1),(3,3),(4,2),(3,2)`.
  - **Modular `(Z/ell)^4` Lattice & `576`-Pair Classification Audit (`0/0/0`):** verifies `169` `(b,t_0)` determinant/Nakayama pairs, verifies Lemma `lem:lattice` `(L_Z)^perp = P^T^{-1}(im H)` directly on `5` modular tori, and enumerates all `576` `(n, N)` pairs (`TT=30, TF=40, FT=6, FF=500`).
