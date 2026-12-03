# Metric Quotient of the Ebin Distance by Diffeomorphisms Is a Ray: Constructive Lean 4 Volume-Ray Pseudometric Laws, Zero-Axiom [] Quotient Rigidity & Conformal Scaling

- **Original Paper:** Washington Mio, [arXiv:2612.03599](https://arxiv.org/abs/2612.03599)
- **Date (UTC):** 2026-12-03T04:38:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0aec5efc41e7fb59`), Lean 4.36.0 `3/3` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_ebin_quotient_ray.py`](src/verify_ebin_quotient_ray.py), [`lean/EbinQuotientRay.lean`](lean/EbinQuotientRay.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Washington Mio ([arXiv:2612.03599](https://arxiv.org/abs/2612.03599), *The metric quotient of the Ebin distance by diffeomorphisms is a ray*) proves that on any closed connected smooth `n`-manifold (`n >= 1`), the pseudometric induced by the Ebin `L^2` distance on `Met(M)/Diff(M)` depends solely on total volume and dimension (collapsing equal-volume orbits to distance zero and answering Clarke's separation question negatively for `n >= 2`), so the metric quotient is isometric to the ray `(0, inf)`.

## Our Verified Contribution

1. **Volume-Ray Pseudometric Laws, Zero-Axiom `[]` Universal Pullback-Quotient Rigidity & Conformal Scaling (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) complete pseudometric & exact ray-additivity laws for the Clarke-Ebin volume-ray pullback `d(g1, g2) = |r(g1) - r(g2)|` (`d >= 0`, symmetry, triangle inequality, `d(g1, g2) = 0 <-> r(g1) = r(g2)`, and exact ray additivity along ordered volumes); (b) **ZERO-AXIOM `[]`** universal pullback-quotient rigidity: for ANY positive-definite metric space `(Y, dY)` and map `f : X -> Y`, `dX(x, y) = 0 <-> f x = f y` and `dX` descends well-definedly to `X / ~`; and (c) exact `n`-dimensional conformal scaling `(c1 * c2)^n = c1^n * c2^n` and strict dimensional monotonicity `16*n < 16*(n + 1)`.
2. **942-Case Clarke-Ebin Volume-Ray & Conformal-Scaling Audit (Python `0/0/0`):** Audits `864` exact volume-ray metric triples, `30` dimensional `d_Ebin^2 = (16/n)*(r1 - r2)^2` monotonicity checks, and `48` conformal determinant scalings.
