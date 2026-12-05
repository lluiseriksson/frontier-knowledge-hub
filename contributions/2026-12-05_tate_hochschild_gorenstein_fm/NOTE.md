# Derived Reconstruction of Graphs & Surfaces via Tate--Hochschild & Gorenstein Loci (arXiv:2610.13488)

- **Author:** Oscar Harr (Copenhagen Centre for Geometry and Topology)
- **Core Results:**
  - **Tate--Hochschild = Singular Chains at Infinity (`Theorem mainthm:tate-hochschild-cohomology`):** For a second-countable `d`-dimensional `k`-homology manifold `X`, establishes `HH^{sg}(Shv_X[D(k)]) ~= C_bullet^inf(X; k)[-2d + 1] = fib(C_bullet(X; k) -> C_bullet^{lf}(X; k))[-2d + 1]`, connecting continuous non-compactness to ends of spaces.
  - **Gorenstein Locus & Topological Reconstruction (`Theorem mainthm:gorenstein-locus`, `mainthm:reconstruction`):** Identifies the Gorenstein locus `reg(Shv_X[D(k)])` with sheaves supported on `X_{reg}` (where `omega_X` is invertible), proving no non-trivial Fourier-Mukai pairs exist among locally compact triangularizable 1-manifolds (graphs), finite-type surfaces, or 3-spheres.
- **Verification:** `verify_tate_hochschild_gorenstein_fm.py` + `TateHochschildGorensteinFm.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
