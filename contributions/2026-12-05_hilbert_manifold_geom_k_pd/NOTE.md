# Geometric `K`-Homology and Operator `K`-Theory for Hilbert Manifolds (arXiv:2608.26560)

- **Author:** Doman Takata (Niigata University)
- **Core Results:**
  - **Infinite-Dimensional `K`-Theoretic Poincaré Duality (`Main Theorem`):** For an infinite-dimensional Hilbert manifold `M` satisfying Assumption `Katei`, constructs a homomorphism `Phi: K_*^{geo}(M) -> K_*(A(M))` from Baum-Douglas geometric `K`-homology to the operator `K`-theory of Gong-Wu-Yu's associated `C^*`-algebra `A(M)`, and proves non-triviality on nontrivial Hilbert manifolds.
  - **Finite-Dimensional Gysin Model (`Section 1`):** Formulates Poincaré duality (`PD_X: H_*(X) -> H^{dim X - *}(X)`) and Baum-Douglas bordism cycles purely via normal-bundle Thom isomorphism `s_!`, open extension `iota_!`, and fiber integration `varpi_!` so the finite-dimensional step stabilizes cleanly to Hilbert manifolds via Bott periodicity.
- **Verification:** `verify_hilbert_manifold_geom_k_pd.py` + `HilbertManifoldGeomKPd.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).