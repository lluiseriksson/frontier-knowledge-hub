# The Decomposition Relations Alone Present the Goncharov Lie Coalgebra (arXiv:2609.02307)

- **Author:** Ko Aoki (University of Copenhagen)
- **Core Results:**
  - **Minimal Presentation (`Main Theorem xwzp4u`):** Shows that for every field `F` and every weight `n >= 1`, the `Q`-vector space `G_n(F) = H_{n, 2n-1}^{E_infty}(BGL_*(F); Q)` in the Kupers-Rudenko-Sierra Goncharov Lie coalgebra `G(F)` is presented solely by correlator generators `Cor(x_0, ..., x_n)` and the **decomposition relation** alone (homogeneity, cyclic symmetry, AND shuffle relations all follow symbolically).
  - **Star Term Formula (`Lemma star`):** Computes the star-tree projection of the universal spanning-tree symbol `S_n(s_0, ..., s_n)` as `st_j S_n(s_0, ..., s_n) = (-1)^{n+j} s_0 s_j \otimes (L_j \shuffle R_j)` for `1 <= j <= n`, isolating `binom(n-1, j-1)` shuffled branches (`sum = 2^{n-1}`) that directly synthesize both cyclic and shuffle identities.
- **Verification:** `verify_goncharov_lie_decomposition_only.py` + `GoncharovLieDecompositionOnly.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).