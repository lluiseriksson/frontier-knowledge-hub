# Sharpness of a Lower Bound for the First Nonzero Neumann Eigenvalue of the p-Laplacian (`arXiv:2612.11469`)

Pure-stdlib exact rational Taylor-envelope verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of Dirichlet–Neumann eigenvalue comparisons on rhombic double cones $\Gamma_\beta^{(n)}$ (arXiv:2612.11469):

- Exact rational verification of the $\Lambda \le \lambda^{DN}_p(C_\beta) \le \Lambda / \cos^p(\beta/2)$ comparison sandwich and monotonicity of $(n-1)/n$ exponents.
- Ordering of limiting Bessel/Laplacian eigenvalues $j_{0,1}^2 < \pi^2 < j_{1,1}^2$.

## Files
- `verify_neumann_eigenvalue_p_laplacian.py` — pure-stdlib zero-float Neumann/BCT bound verifier.
- `lean/NeumannEigenvaluePLaplacian.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
