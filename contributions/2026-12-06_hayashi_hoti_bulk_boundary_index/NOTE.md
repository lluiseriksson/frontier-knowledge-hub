# Index Theory and Bulk-Boundary Correspondence for Inversion-Symmetric Second-Order Topological Insulators

- **arXiv:** [2509.09240](https://arxiv.org/abs/2509.09240)
- **Author:** Shin Hayashi
- **Domain:** Index Theory, Equivariant K-Theory & Topological Phases of Matter
- **Theorem Target (`#1051`):** Theorems `theorem3D` (`Bulk-hinge correspondence`), `theorem2D` (`Bulk-corner correspondence`), and Lemma `symindeven` (*Index theory and bulk-boundary correspondence for inversion-symmetric second-order topological insulators*)

## Core Results Captured

1. **Evenness of Symmetry-Based Indicators in `K^0_{\Z/2}(\tilde{T}^3)` (Lemma `symindeven`):**
   Using the representation ring `R(\Z/2) = \Z[t]/(t^2 - 1)` at the 8 inversion-invariant TRIM points `\Gamma_i^3 \in \tilde{T}^3`, any `\Z/2`-equivariant Bloch vector bundle `E_B` restricts to `n_+(\Gamma_i^3) + n_-(\Gamma_i^3) t` and satisfies `\mu_{3D}(E_B) := -\sum_{i=1}^8 n_-(\Gamma_i^3) \equiv 0 \pmod 2` inside `\Z/4`, defining a well-posed `\Z/2`-valued indicator `\frac{1}{2}\mu_{3D}: K^0_{\Z/2}(\tilde{T}^3) \to \Z/2`.
2. **3D Inversion-Symmetric Bulk-Hinge Correspondence (Theorem `theorem3D`):**
   Under spectral gap conditions on the four surface half-plane Toeplitz operators `H^1(t), ..., H^4(t)`, the four hinge quarter-plane Toeplitz families `H^j(t)` (`j = a, b, c, d`) are self-adjoint Fredholm operators satisfying inversion spectral-flow pairing `sf_a(H) = -sf_c(H)`, `sf_b(H) = -sf_d(H)`, and `(1/2)\mu_{3D}(H) \equiv sf_a(H) + sf_b(H) \pmod 2`.
3. **2D Bulk-Corner Correspondence via `K_\pm`-Theory & Wiener-Hopf Extension (Theorem `theorem2D`):**
   Under anticommuting chiral symmetry `\Pi I = -I \Pi`, trivial partial indices in matrix Wiener-Hopf factorizations canonically extend gapped bulk Hamiltonians over `S^2 \times T^k`, relating `K_{\Z/2}` to `K_\pm` via Thom isomorphism and proving `(1/2)\mu_{2D}(H) \equiv index_a(H) + index_b(H) \pmod 2`.

## Verification Artifacts

- `verify_hayashi_hoti_bulk_boundary_index.py`: Zero-float stdlib Python check verifying (1) exact representation ring `R(\Z/2) = \Z[t]/(t^2 - 1)` TRIM evaluation and indicator parity `\mu_{3D} in {0, 2} \pmod 4` across 3D Wilson-Dirac inversion-symmetric lattice models `H_{3D}(z,w,t)` (`I = \tau_z \otimes \sigma_0`), and (2) quarter-plane hinge/corner inversion sign cancellation (`sf_a + sf_c = 0`, `sf_b + sf_d = 0`) and `K^1_\pm` parity congruences.
- `HayashiHotiBulkBoundaryIndex.lean`: Lean 4.36.0 formalization of 20 TRIM fixed-point count `2^3 = 8`, indicator halving `2 * k`, and Fredholm corner-index pairing identities (`-DwarningAsError=true`, `0 omega`, `0 bad axioms`).
