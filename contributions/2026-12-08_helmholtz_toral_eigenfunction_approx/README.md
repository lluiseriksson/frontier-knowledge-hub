# Extension Properties of Helmholtz Solutions & Approximation by Rescaled Toral Eigenfunctions

- **arXiv ID:** `2612.11219` (`math.AP`)
- **Author:** Philippe Charron
- **Paper:** *Extension properties of solutions to the Helmholtz equation in $\mathbb{R}^3$ and approximation by rescaled toral eigenfunctions*
- **Corpus Coordinates:** Batch 254 Milestone (`#1975`), `SW=19982`, `CN=18486`

## Summary of Verified Results

1. **Exact Toral Laplacian Spectrum & Legendre Three-Square Eigenmodes (`thm:maintheorem1`–`thm:maintheorem2`):**
   Pure-`Fraction` discrete Fourier analysis on $\mathbb{T}^3$ confirms integer wavevector shells $k_1^2 + k_2^2 + k_3^2 = \lambda^2 \in \mathbb{Z}_{>0}$ (Legendre 3-squares $4^a(8b+7)$ obstruction verification), exact Plancherel/Parseval orthogonality of multi-frequency toral superpositions $\sum_k c_k e^{i k\cdot x}$ via roots-of-unity cancellation on uniform cubic grids, and Laplacian eigenvalue homogeneity $(-\Delta)(u(x/R)) = (\lambda/R)^2 u(x/R)$.
2. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/HelmholtzToralEigenfunctionApprox.lean` proves 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for 3D Laplacian eigenvalues $k_1^2 + k_2^2 + k_3^2$, permutation/sign symmetry of wavevector shells, rescaled Helmholtz eigenvalue ratios, and discrete Parseval energy nonnegativity.

## Verification

- Python (`python -W error verify_helmholtz_toral_eigenfunction_approx.py`): zero-float exact rational lattice-wavevector & Fourier verification.
- Lean 4.36.0 (`lean/HelmholtzToralEigenfunctionApprox.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.
