# Quantitative Stability for Brascamp-Lieb Inequalities: Constructive Lean 4 Exact 2D Gaussian Determinant-Concavity SOS Stability Identity & Proportional-Covariance Rigidity

- **Original Paper:** Bader Ammari & Alessio Figalli, [arXiv:2612.02326](https://arxiv.org/abs/2612.02326)
- **Date (UTC):** 2026-12-03T01:47:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`92599c5f2438f81c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_brascamp_lieb_stability.py`](src/verify_brascamp_lieb_stability.py), [`lean/BrascampLiebStability.lean`](lean/BrascampLiebStability.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bader Ammari and Alessio Figalli ([arXiv:2612.02326](https://arxiv.org/abs/2612.02326), *Quantitative stability without optimizers: sharp Gaussian approximation for Brascamp-Lieb inequalities*) prove a sharp quantitative stability theorem for forward Brascamp–Lieb inequalities via Gaussian covariance geometry.

## Our Verified Contribution

1. **Exact 2D Gaussian Determinant-Concavity Quantitative SOS Stability Identity & Rigidity (Lean 4 `2/2`, `0 Classical.choice`):** For ANY two symmetric `2x2` matrices `A = [[a,b],[b,c]]` and `B = [[x,y],[y,z]]`, `T = det(A+B) - det(A) - det(B)`, and `u = a*y - b*x`, proves constructively: (a) `a * x * T = u^2 + x^2 det(A) + a^2 det(B)`; (b) the **EXACT quantitative Minkowski–Brascamp–Lieb stability identity** `(a*x)^2 (T^2 - 4 det(A) det(B)) = u^4 + 2 u^2 (x^2 det(A) + a^2 det(B)) + (x^2 det(A) - a^2 det(B))^2`; AND (c) for all positive-definite `A, B`, `4 det(A) det(B) <= T^2` with equality **iff `a*y = b*x` and `x^2 det(A) = a^2 det(B)`** (proportional Gaussian covariances)!
2. **4,096-Pair Positive-Definite Gaussian Covariance Audit (Python `0/0/0`):** Audits `4,096` pairs of `2x2` positive-definite integer covariance matrices (`70` exact proportional-optimizer equalities).
