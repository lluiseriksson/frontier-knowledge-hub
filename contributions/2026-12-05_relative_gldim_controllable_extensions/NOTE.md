# Relative Global Dimension of Controllable & Tensor Extensions (arXiv:2609.31642)

- **Authors:** Kostiantyn Iusenko, Roger R. Primolan (Universidade de São Paulo)
- **Core Results:**
  - **Controllable Extensions & Bilateral Radical Criterion (`Thm teo:BilateralIdealIsControllable`):** Establishes `gldim(A / A J(B) A) <= gldim(A, B)` in general, proving equality (`controllable`) whenever the Jacobson radical `J(B)` is a two-sided ideal of `A`, and realizes every finite-dimensional algebra `C` as `A / J(B)` with `gldim(A, B) = gldim(C)`.
  - **Tensor Additivity & Arbitrary Gap Families (`Thms teo:ComputesGlobalDimensionOfTensorProductOfExtensions, teo:RelativeKunnethFormula`, `Sec 5`):** Proves `gldim(A x C, B x D) = gldim(A, B) + gldim(C, D)` for homologically controllable extensions via a relative Künneth theorem, while exhibiting non-controllable zigzag radical-square-zero extensions achieving any gap `N = gldim(A_N, B_N) - gldim(A_N // B_N)`.
- **Verification:** `verify_relative_gldim_controllable_extensions.py` + `RelativeGldimControllableExtensions.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
