# Equidistribution of Curves in Hypersurfaces of Low Degree (arXiv:2611.17120)

- **Source:** Ariane Burel, *Equidistribution of curves in hypersurfaces of low degree*, [arXiv:2611.17120](https://arxiv.org/abs/2611.17120).
- **Domain:** Algebraic Geometry / Motivic Circle Method (`K_0(Var)` / `Mhat`)

## Core Technical Mechanism
1. **Exponential Dimension Threshold (Thm B / `th_main_intro`):** Over `C`, a smooth hypersurface `V \subset P^n` of degree `d` satisfies Faisant's equidistribution principle along any smooth projective curve `C` of genus `g` and `0`-dimensional jet locus `S` of total multiplicity `l = \sum l_p` once `n >= 2^d (d - 1)` for `d >= 3`, or `n >= 2^(d+1) (d - 1) = 8` for `d = 2`.
2. **Expected Dimension Formulas (Cor C):** Setting `xi_e = (n - d + 1) e - n(g - 1) - n l` for the naive section space over `J(C) x \tilde W`, the relative dimension of `Hom^e(C, V | W)` over `J(C) x W` is `xi_e - 1 + l = (n - d + 1) e - n(g - 1) - 1 - (n - 1) l`, and over `C` equals `(n - d + 1) e - (n - 1)(g - 1) - ((n - 1) l - dim W)`.
3. **Jet Space & Codimension Accounting:** Each multiplicity-`l_p` point contributes `dim Hom(l_p p, V) = (n - 1) l_p`, so `dim Hom(S, V) = (n - 1) l` and the jet constraint codimension is `c_W = (n - 1) l - dim W`.
4. **Hodge-Deligne Leading Weight Consistency (Cor D):** Multiplication of the renormalized Euler product factor by `(uv)^(xi_e - 1 + l) ((u+1)(v+1))^g [W]` shifts the top `(u, v)`-bidegree to `(n - d + 1) e - (n - 1)(g - 1) - ((n - 1) l - dim W)`, matching `dim Hom^e(C, V | W)` identically.

## Files
- `verify_burel_motivic_curve_equidistribution.py`: zero-float exact verification of dimension thresholds, affine-vs-projective normalization identities, threshold degree bounds `max(theta_1^0, theta_2^0, 1 + 1_{d=2}, tau)`, and Hodge-Deligne top-degree polynomial invariance.
- `BurelMotivicCurveEquidistribution.lean`: 20 kernel-checked theorems in Lean 4 (zero `omega`, zero bad axioms).
