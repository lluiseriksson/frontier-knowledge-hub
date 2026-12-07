# Cycle #1347 — Density of Zeros of Genus Polynomials in the Complex Plane

- **Source:** [arXiv:2612.07021](https://arxiv.org/abs/2612.07021) (`math.CO`)
- **Authors:** Yichao Chen, Yan Yang
- **Scope:** Zero-float exact verification of the subforest matching-number polynomial $Z_T(x)$ (matching $Z_{P_4}(x) = 1 + 5x + 2x^2$) and Proposition `prop:tree-correspondence` $g_{G_T}(x) = 2^{e(T)} Z_T(x)$, $O(n^2)$ tree-DP exact agreement against subforest brute force, and exact integer Hurwitz minor witness breaking Hurwitz stability (`thm:stable`), plus 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, zero float): [`verify_genus_poly_zeros_outerplanar.py`](verify_genus_poly_zeros_outerplanar.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`GenusPolyZerosOuterplanar.lean`](lean/GenusPolyZerosOuterplanar.lean)
