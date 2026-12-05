# Partially Completed Cohomology & CM Local-Global Compatibility (arXiv:2612.01671)

- **Source:** Bence Hevesi and Vaughan McDonald, *Partially completed cohomology and local-global compatibility over CM fields*, [arXiv:2612.01671](https://arxiv.org/abs/2612.01671).
- **Domain:** Algebraic Number Theory / Shimura Varieties & Completed Cohomology

## Core Technical Mechanism
1. **Middle-Degree Concentration via `U(m+n, m+n)` (`Th: key theorem on middle degree coh`):** Embedding `Res_{F/F^+} GL_n` into the boundary Levi `Res_{F/F^+} GL_n x U(m, m)` of a larger unitary group `Gtilde_{m+n} = U(m+n, m+n)` (middle degree `d_k = k^2 [F^+ : Q]`) and localizing at a non-Eisenstein, decomposed-generic auxiliary `U(m,m)` factor kills boundary torsion in degrees `i != d_{m+n}` up to `p^{N_2} Delta_q^{N_1}`.
2. **Exact Boundary vs Middle-Degree Polynomial Factorization (`eq_middledegeineq`):** Comparing `d_{m+n_0} + d_{n-n_0} + (4mn - 4m n_0 + 2n n_0 + n^2 - 3 n_0^2) Sigma^T` against `d_{m+n}` factors cleanly through `(n - n_0) > 0`:
   `(m+n)^2 - (m+n_0)^2 - (n-n_0)^2 = 2(n - n_0)(m + n_0)` and `4mn - 4m n_0 + 2n n_0 + n^2 - 3 n_0^2 = (n - n_0)(4m + n + 3 n_0)`.
3. **Asymptotic `[F^+ : Q]` Slope Threshold (`Sigma^T / [F^+ : Q] < 1/2`):** Dividing out gives `c := Sigma^T / [F^+ : Q] < (1/2) * (m + n_0) / (m + (n + 3 n_0)/4)`, solved explicitly for all integers `m > (1/2) * ((n + 3 n_0) c - 2 n_0) / (1 - 2c)`. Whenever one prime lies outside `T` (`Sigma^T >= 1`), strict `c < 1/2` explains the intrinsic condition `[F^+ : Q] >= 3` (`F^+ != Q`) separating CM integral local-global compatibility without nilpotent ideals (`Th: LGC without nilp ideal`).
4. **Hodge-Tate Labelled Shifts:** For `Res_{F/Q} GL_n`, labelled weights satisfy `lambda_{tau,1} + n - 1 > ... > lambda_{tau,n}`, matching the lifted `U(m,m)` shifts `lambda_{tilde tau, 1} + 2m - 1 > ... > lambda_{tilde tau, 2m}`.

## Files
- `verify_cm_partially_completed_cohomology.py`: zero-float exact rational & SymPy verification of the unitary middle-degree factorization, Lazard `p`-adic manifold dimension polynomial, explicit cutoff `m(n, n_0, c)` across `c < 1/2`, and Hodge-Tate strict separation.
- `CmPartiallyCompletedCohomology.lean`: 20 kernel-checked theorems in Lean 4 (zero `omega`, zero bad axioms).
