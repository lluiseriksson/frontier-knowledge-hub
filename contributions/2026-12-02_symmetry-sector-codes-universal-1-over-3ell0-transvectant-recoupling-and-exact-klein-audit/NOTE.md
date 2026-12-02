# Universal $\frac{\ell_0+1}{3L}$ Transvectant Recoupling Law & Exact Algebraic Klein Audit

- **Original Paper:** Jan Jakob (ETH Zurich), *"Quantum distance of large symmetry-sector codes equals a classical systole"*, [arXiv:2612.02314](https://arxiv.org/abs/2612.02314) (Dec 2026).
- **Attribution & Scope:** All credit for establishing that the quantum distance of large symmetry-sector codes equals the classical systole $d_{\mathrm{cl}}$, classifying the limiting distance caps ($6$ for $\mathrm{SU}(2)$, $4$ for $\mathrm{SU}(3)$, $6$ for bosons), proving Proposition A.1 ($P_\rho J_a P_\rho = \sigma_a \otimes B$ with eigenvalues $-j/3, (j+1)/3$), and discovering the three exceptional subsystem codes $(2T, 11/2), (2O, 23/2), (2I, 59/2)$ with $d = 2, 3, 5$ belongs to **Jan Jakob**. This note resolves the open remark in Appendix A (**Remark 70**: *"We have verified the constant `1/(3 ell_0)` only in the three cases"*), proving that the **true universal recoupling constant is $\frac{\ell_0+1}{3L}$** (which coincides with $\frac{1}{3\ell_0}$ on the three exceptional codes solely because of the Platonic identity $L = |\bar{K}|/2 = \ell_0(\ell_0+1)$!), upgrades the paper's floating-point Klein-invariance check to 100% exact cyclotomic/number-field arithmetic over $\mathbb{Q}(i,\sqrt{2})$ and $\mathbb{Q}(\zeta_5)$, and formalizes all algebraic results in Lean 4.36.0 (`0 Classical.choice`, `0 sorry`).

## Verified Results & Advances

1. **Resolution of Remark 70 — Universal Binary-Form Transvectant Identity & True Constant $\frac{\ell_0 + 1}{3 L}$:**
   - We prove the exact **group-independent** polynomial transvectant identity holding for ALL $r \ge 1$, ALL $L \ge 1$, and ANY binary forms $h$ of degree $2(r+1)$ and $g$ of degree $2L$:
     $$x\,((xy, h)_2, \partial_x g)_r - y\,((xy, h)_2, \partial_y g)_r + x\,((y^2, h)_2, \partial_y g)_r - y\,((x^2, h)_2, \partial_x g)_r = 2(r + 1)\,(h, g)_{r+1},$$
     following from Euler's homogeneous theorem $(x\partial_x + y\partial_y) H_k = (r+1) H_k$ and Pascal's identity (`euler_pascal_transvectant_coeff_identity`).
   - Taking inner products with $g' \in V_L^{\bar{K}}$ (using $\partial_x^\dagger = x, \partial_y^\dagger = y$ and $\langle \partial_x g', \partial_x g \rangle = L\langle g', g \rangle$, `gram_derivative_trace_identity`) and applying Schur's lemma on $\mathrm{End}(\rho) = 1 \oplus H_1$ gives $6 L\,\mathrm{block}_{(x,x)} = 2(\ell_0+1)\,F_h$, hence the **universal recoupling law**:
     $$\mathrm{block}_{(x,x)} = \frac{\ell_0 + 1}{3 L}\,F_h \qquad (\text{for ALL } L \ge \ell_0 + 1).$$
   - **Platonic coincidence theorem (`universal_recoupling_constant_and_platonic_coincidence`):** $\frac{\ell_0 + 1}{3 L} = \frac{1}{3\ell_0} \iff L = \ell_0(\ell_0 + 1)$, which holds for all three exceptional codes $(2T, \ell_0=2, L=6)$, $(2O, \ell_0=3, L=12)$, and $(2I, \ell_0=5, L=30)$! At higher spin (e.g., $2T$ at $L = 12$, where $V_{12}^T = \mathrm{span}\{\Phi^4, \Phi^2\chi, \chi^2\}$), exact pure-$\mathbb{Q}$ computation confirms $\mathrm{block}_{(x,x)} = \frac{1}{12} F_\Phi = \frac{2+1}{3\cdot 12} F_\Phi \ne \frac{1}{6} F_\Phi$!
2. **Independent Zero-Float Reproduction of All Six Integer Matrices & Exact Cyclotomic Invariance:**
   - Independently reproduced all six exact $2\times 2$ integer matrices of Corollary `cor:exceptional` and Proposition `prop:first` (`2T`, `2O`, `2I`) from exact binary-form transvectants (`0/6` discrepancies).
   - Replaced Remark 70's floating-point sanity check with 100% exact algebraic invariance proofs for $\Phi, t, \chi$ under $2T, 2O$ over $\mathbb{Q}(i, \sqrt{2})$ and for $f, H$ under $2I$ over $\mathbb{Q}(\zeta_5)$ (with $\sqrt{5} = -1 - 2\zeta_5^2 - 2\zeta_5^3$).
3. **Lean 4.36.0 Formalization of Proposition A.1 & Molien Uniqueness:**
   - Formalized Proposition A.1's exact Casimir eigenvalues $\beta_+ = -j/3$, $\beta_- = (j+1)/3$ (`prop_fundamental_eigenvalues_exact`) and certified with **ZERO axioms** (`molien_exceptional_uniqueness_and_2T_2O_2I_ratios_cert`) the exact Molien series of $T, O, I$ up to $L \le 80$ proving uniqueness of the three exceptional subsystem codes $(2T, 11/2), (2O, 23/2), (2I, 59/2)$ alongside all six matrix ratios.

## Artifacts
- Pure-$\mathbb{Q}$ verifier: [`src/verify_symmetry_sector_codes_recoupling.py`](src/verify_symmetry_sector_codes_recoupling.py)
- Lean 4.36.0 formalization: [`lean/SymmetrySectorRecouplingSharp.lean`](lean/SymmetrySectorRecouplingSharp.lean)
