# Cycle #1394 — A 4.575 Approximation for Euclidean Minimum-Weight Triangulation

- **Source:** [arXiv:2612.07305](https://arxiv.org/abs/2612.07305) (`cs.CG`)
- **Authors:** Sina Azizeddin, Pouria Mahmoudkhan, Soheil Mohammadkhani
- **Scope:** Exact rational (`fractions.Fraction`) and quadratic-field $\mathbb{Q}(\sqrt{3})$ verification of the approximation constants and structural invariants from `thm:main` and Corollaries `cor:edge-cost-norms` & `cor:planar-norms`: exact $\mathbb{Q}(\sqrt{3})$ identity $\sigma = \frac{2(1+\sqrt{3})^2}{\sqrt{3}} = 4 + \frac{8}{3}\sqrt{3}$ satisfying $(3\sigma - 12)^2 = 192$ ($3\sigma^2 - 24\sigma - 16 = 0$), certified rational bracketing $\rho = \frac{4+3\sqrt{3}}{2\ln(1+\sqrt{3})} \in (\frac{457496}{100000}, \frac{457497}{100000})$, $\sqrt{2}\rho < 6.47$, Euler planar triangulation edge/face counts ($3n - 3 - h$, $2n - 2 - h$) and empty-pocket proper one-/two-chain index invariants (`def:proper-one-chain`, `def:two-chain`, `thm:ps-empty`), plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction`/$\mathbb{Q}(\sqrt{3})$): [`verify_euclidean_mwt_approximation_triangulation.py`](verify_euclidean_mwt_approximation_triangulation.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`EuclideanMwtApproximationTriangulation.lean`](lean/EuclideanMwtApproximationTriangulation.lean)
