# Motivic Absolute Purity after Inverting Characteristics (arXiv:2611.41079)

- **Author:** Fangzhou Jin
- **Core Result:** Proves Déglise's absolute purity conjecture for the motivic sphere spectrum after inverting non-invertible characteristics: for any closed immersion `i : Z -> X` between regular noetherian schemes, `1_X[char(X)]^{-1}` (and hence any cellular motivic spectrum `MGL`, `HZ`, `KGL`) is `i`-pure (`thm:pur1`). Splits into `1/η` (reduced via Mantovani's cobar resolution + Temkin `p`-alterations + torus `G_m^{r-1}` equivariance to `MGL[p^{-1}]`) and `1[η^{-1}]_{(2)}` (reduced over the Nisnevich cover `{Spec Q, Spec D}` with `D = Z_{(p)}[u]/(u^2+p-1)` to cdh vanishing `RΓ_cdh(V, I_cdh^m) = 0` for `m > dim(V) + 2` and `η`-completeness of `K^W_U`).
- **Verification:** `verify_motivic_sphere_absolute_purity.py` + `MotivicSphereAbsolutePurity.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
