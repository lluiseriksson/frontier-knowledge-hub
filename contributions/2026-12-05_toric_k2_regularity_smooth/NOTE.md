# `K_2`-Regularity is Equivalent to Smoothness for Toric Varieties (arXiv:2608.27761)

- **Authors:** Christian Haesemeyer (University of Melbourne), George Henderson-Walshe (Università di Bologna)
- **Core Results:**
  - **Simplicial Criterion (`Theorem thm:K1-intro`):** Over a field of characteristic `0`, a simplicial affine toric variety `X = U(sigma, N)` is smooth iff it is `K_1`-regular.
  - **Non-Simplicial Obstruction (`Theorem thm:K2-intro`):** Any non-simplicial affine toric variety `X = U(sigma, N)` fails to be `K_2`-regular, proven by induction on dimension from the 3-dimensional non-simplicial base case (`Lemma lemma: base case`), showing Vorst's `K_{d+1}` bound drops sharply to `K_2` for all normal affine toric varieties.
  - **Method:** Combines the `NK_1, NK_2` Hochschild-to-`cdh`-differential formulas with Danilov's `M`-graded logarithmic sheaves `tilde{Omega}^q_X(m) = chi^m otimes Lambda^q(V_{Gamma(m)})`.
- **Verification:** `verify_toric_k2_regularity_smooth.py` + `ToricK2RegularitySmooth.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).