# Ralf Meyer (arXiv:2511.00695) — Topological Insulators and Stable Isomorphism vs Isomorphism of Vector Bundles

- **Source:** [arXiv:2511.00695](https://arxiv.org/abs/2511.00695) (`202509_Batumi_conference_report.tex`)
- **Author:** Ralf Meyer (Universität Göttingen)
- **Domain:** C*-Algebras, Bulk-Boundary Correspondence & Topological Insulators

## Core Results

1. **$C^*$-Algebraic Bulk–Boundary Index Mechanism (`eq:extension`):**
   Models translation-invariant finite-range lattice Hamiltonians $H \in C^*(\mathbb{Z}^d) \otimes M_k(\mathbb{C})$ and half-space Toeplitz restrictions $\hat{H} \in \mathcal{T} \otimes C^*(\mathbb{Z}^{d-1}) \otimes M_k(\mathbb{C})$ sitting inside the exact extension:
   $$\mathbb{K} \otimes C^*(\mathbb{Z}^{d-1}) \otimes M_k(\mathbb{C}) \rightarrowtail \mathcal{T} \otimes C^*(\mathbb{Z}^{d-1}) \otimes M_k(\mathbb{C}) \twoheadrightarrow C^*(\mathbb{Z}^d) \otimes M_k(\mathbb{C}).$$
   Flattening an invertible gapped bulk Hamiltonian $H$ via $F = \operatorname{sign}(H)$ gives the Fermi/Bloch spectral projection $p = \frac{1 + F}{2} \in K_0(C(\mathbb{T}^d))$, whose $K$-theory boundary image $\partial[p] \in K_1(\mathbb{K} \otimes C^*(\mathbb{Z}^{d-1}))$ forces topologically protected conducting edge states whenever nonzero.
2. **Bloch Bundles, Wannier Obstructions, and Unstable vs Stable K-Theory:**
   Explains why triviality (exponentially localized Wannier functions) vs stable triviality (vanishing $\widetilde{K}$-class and Chern numbers) motivates unstable/stable vector bundle equivalence for real, complex, "real"/"quaternionic" (time-reversal symmetry), and crystallographic $G$-equivariant Bloch bundles.

## Verification Summary

- `verify_meyer_topological_insulators_bloch_bundles.py`: Exact rational (`Fraction`) computations verifying $F = \operatorname{sign}(H)$ spectral projectors $p = (I + F)/2$ ($p^2 = p$, $\operatorname{tr}(p) = k_{\mathrm{occ}} \in \mathbb{Z}_{\ge 0}$) for multiband lattice Hamiltonians over $M_k(\mathbb{Q})$, exact finite-truncation unilateral shift Toeplitz commutators $[S, S^*] = -E_{0,0}$ ($S^* S - I = 0$ vs rank-1 compact boundary defect $\operatorname{rk}(I - S S^*) = 1$), and bulk-boundary $K_0(\mathbb{T}^d) \cong \mathbb{Z}^{2^{d-1}}$ Betti counts for $d = 1..5$.
- `MeyerTopologicalInsulatorsBlochBundles.lean`: 20 Lean 4.36.0 theorems formalizing spectral projection rank partitioning $k_{\mathrm{occ}} + k_{\mathrm{unocc}} = k$, half-space codimension $d - 1$, Toeplitz compact defect rank-1 bounds, and torus K-theory even Betti sum $2^{d-1}$ (zero bad axioms, zero `omega`).
