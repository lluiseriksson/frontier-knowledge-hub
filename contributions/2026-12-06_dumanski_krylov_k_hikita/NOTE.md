# Equivariant and `K`-Theoretic Hikita Conjecture for Nakajima Quiver Varieties

- **arXiv:** [2509.06226](https://arxiv.org/abs/2509.06226)
- **Authors:** Ilya Dumanski, Vasily Krylov
- **Domain:** Geometric Representation Theory, Algebraic K-Theory & Symplectic Duality
- **Theorem Target (`#1055`):** Theorems `thm: intro equi-homo-hikita`, `thm: intro k-hikita`, ADE Theorem, and Conjecture `conj: intro K-hikita` (*K-theoretic Hikita conjecture for quiver gauge theories*)

## Core Results Captured

1. **Equivariant from Non-Equivariant Homological Hikita Conjecture (Theorem `thm: intro equi-homo-hikita`):**
   Using a deformation factorization method over the flavor Lie algebra `\mathfrak{f} = \mathrm{Lie}(F)` (localization on `\widetilde{\mathfrak{M}}_Q(\mathbf{v}, \mathbf{w})^t` matching Coulomb fixed-point fibers `\mathbb{C}[\mathcal{M}_Q(\mathbf{v}, \mathbf{w})_{\mathfrak{f}}^{\nu(\mathbb{C}^\times)}]_t`), proves that knowing the ordinary Hikita isomorphism `H^*(\widetilde{\mathfrak{M}}_Q(\mathbf{v}', \mathbf{w}'), \mathbb{C}) \simeq \mathbb{C}[\mathcal{M}_Q(\mathbf{v}', \mathbf{w}')^{\nu(\mathbb{C}^\times)}]` across all `(\mathbf{v}', \mathbf{w}') \le (\mathbf{v}, \mathbf{w})` implies the full equivariant Hikita-Nakajima isomorphism over `\mathbb{C}[(\mathfrak{t}_{\mathbf{v}}/S_{\mathbf{v}}) \times \mathfrak{f}]`.
2. **`K`-Theoretic Hikita Conjecture Reduced to Homological Hikita (Theorem `thm: intro k-hikita`):**
   Formulates the `K`-theoretic Hikita conjecture `K^F(\widetilde{\mathfrak{M}}_Q(\mathbf{v}, \mathbf{w})) \simeq \mathbb{C}[\mathcal{M}_Q^\times(\mathbf{v}, \mathbf{w})_F^{\nu(\mathbb{C}^\times)}]` using Braverman-Finkelberg-Nakajima `K`-theoretic Coulomb branches and proves via completed quantized Coulomb branch isomorphisms that equivariant homological Hikita implies `K`-theoretic Hikita!
3. **Proof for ADE Quivers & Weight-Space Fixed-Point Parametrization:**
   Verifies both homological and `K`-theoretic equivariant Hikita conjectures for arbitrary finite ADE quivers (via generalized affine Grassmannian slices and global Demazure/Weyl modules), deducing that `\nu(\mathbb{C}^\times)`-fixed points on `\mathcal{M}_Q^\times` form a single point iff the weight space `V(\lambda)_\mu \neq 0` (`\lambda = \sum w_i \omega_i`, `\mu = \lambda - \sum v_i \alpha_i`) and `\mathbb{C}[(\mathcal{M}_Q^\times)^\nu_F]` is flat over `F`.

## Verification Artifacts

- `verify_dumanski_krylov_k_hikita.py`: Zero-float stdlib Python check verifying (1) Nakajima quiver dimension `2 * (\mathbf{v} \cdot \mathbf{w} - \frac{1}{2}\mathbf{v}^t C_Q \mathbf{v}) = \dim \widetilde{\mathfrak{M}}_Q(\mathbf{v}, \mathbf{w})` and weight-space formula `\lambda - \sum v_i \alpha_i` positivity/dominance for ADE Dynkin types `A_2, A_3, D_4`, and (2) fixed-point schematic Hilbert-dimension equality `\dim K^0(\widetilde{\mathfrak{M}}_Q) = \chi(\widetilde{\mathfrak{M}}_Q) = \dim V(\lambda)_\mu` across standard minimal & adjoint Grassmannian quiver representations.
- `DumanskiKrylovKHikita.lean`: Lean 4.36.0 formalization of 20 Nakajima dimension parities, gauge-framing torus rank `v_i + w_i`, and highest-weight subtraction identities (`-DwarningAsError=true`, `0 omega`, `0 bad axioms`).
