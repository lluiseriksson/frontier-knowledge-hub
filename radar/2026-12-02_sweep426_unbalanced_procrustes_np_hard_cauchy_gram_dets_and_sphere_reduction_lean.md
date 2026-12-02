# Sweep #426 — The Unbalanced Procrustes Problem Is NP-hard: Constructive Lean 4 Proofs of 2x2 & 3x3 Cauchy-Gram Strong-Concavity Determinants (lem:strong_concav) & Grassmannian-to-Sphere Reduction (lem:sphereReduction) (`arXiv:2612.01913`)

- **Date (UTC):** 2026-12-02T20:29:28Z
- **Original author(s):** Kevin Shu ([arXiv:2612.01913](https://arxiv.org/abs/2612.01913))
- **Contribution:** `contributions/2026-12-02_unbalanced-procrustes-np-hard-cauchy-gram-dets-and-sphere-reduction-lean` (#409)
- **Verification:** Python `0/0/0` (`c22f64ba71c36f93`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Constructive Lean 4 Formalization (`4/4`, `0 Classical.choice`):** proves the exact cleared-denominator `2x2` and `3x3` Cauchy-Gram determinant factorizations `det(G_m) > 0` for pairwise distinct `c_i > 0` (`lem:strong_concav`), the homogeneous Grassmannian-to-sphere identity `<P, Z> = s^2*tr(P) - y^T P y` (`lem:sphereReduction`), and the `n=4, m=3` hypercube Stiefel certificate.
  - **Exact Pure-`Q` Sylvester & Sign-Invariance Audit:** verifies `18` leading principal minors (`m = 1..6` across `3` families, confirming `lambda_min(G) > 0`), duplicate-entry sharpness (`det = 0`), exact rational Stiefel bases for `n = 3, 4`, and `8`-pattern diagonal sign invariance.
