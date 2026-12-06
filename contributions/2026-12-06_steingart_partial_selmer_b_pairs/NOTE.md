# Cycle #1025 - Rustam Steingart (arXiv:2510.00775): Partial Bloch-Kato Selmer Groups as Delta Functors

- **Source:** arXiv:2510.00775 (*Partial Bloch--Kato Selmer groups of $B$-pairs as delta functors*, Rustam Steingart).
- **Topic:** Extends Yiwen Ding's degree-1 partial Bloch-Kato Selmer groups $H^1_{g,J}(G_K, W)$ on partially de Rham positive $E$-$B$-pairs $\mathcal{BP}_E^{J,\mathbf{n}}$ to all cohomological degrees as a cohomological delta functor ($H^1_{g,J}(W) \cong \operatorname{Ext}^1_{\mathcal{BP}_E^{J,\mathbf{n}}}(B_E, W)$), proving an Euler-Poincaré characteristic formula $-\operatorname{rank}(W)([K:\mathbb{Q}_p] - |J|) = \sum_{i=0}^2 (-1)^i \dim_E H^i_{g,J}(W)$ and perfect Tate local duality under $\chi_D = \chi_{\mathrm{cyc}} / \delta$.
- **Key Verified Facts:**
  - Exact integer verification of the Steingart Euler-Poincaré formula, Tate duality pairings $\dim H^i_{g,J}(W) = \dim H^{2-i}_{g,J}(W^*(\chi_D))$, and extension additivity across $0 \to W' \to W \to W'' \to 0$.
  - Verification of the boundary specializations ($J = \emptyset$ Galois cohomology, $J = \Sigma_K$ classical Bloch-Kato $\chi(W) = 0$, $|J| = [K:\mathbb{Q}_p]-1$ analytic Lubin-Tate $(\varphi,\Gamma)$-module cohomology) and the strict filtration flag $0 \subseteq H^1_g(W) = H^1_{g,J_d}(W) \subsetneq \dots \subsetneq H^1(W)$.
  - 20 Lean 4 theorems verify Euler-Poincaré rank differences, Tate duality shifts $2 - i$, and embedding-set bounds in pure constructive `Nat`.
