# Spectral Sah Algebra Lift of Spherical Scissors Congruence and Nonzero `K_{2n}` Groups

- **arXiv:** [2509.18009](https://arxiv.org/abs/2509.18009)
- **Authors:** Inbar Klang, Josefien Kuijper, Cary Malkiewich, David Mehrle, Thor Wittich
- **Domain:** Algebraic K-Theory, Scissors Congruence & Equivariant Stable Homotopy
- **Theorem Target (`#1040`):** Theorems `A`/`cor:spectral_Sah_alg_is_Hopf`, `B`/`cor:hopf_alg_struct_agree`, and `C`/`cor:nonzero_subalg` (*Higher Spherical Scissors Congruence I: Hopf Algebra*)

## Core Results Captured

1. **Spectral Sah Algebra (`Theorem A` / `cor:spectral_Sah_alg_is_Hopf`):**
   Lifting reduced spherical scissors congruence spectra `K_tilde(P^{S^{n-1}}_{O(n)})` to an orthogonal spectrum diagram `S_fun: Dip -> Sp^O` (`S_fun(V) = S^{-V} \wedge \Sigma ST(V)` via Zakharevich-Malkiewich Thom spectra of doubly-suspended Tits complexes), the wedge `S := \bigvee_{n >= 0} K_tilde(P^{S^{n-1}}_{O(n)})` inherits an `(E_\infty, E_1)`-Hopf algebra spectrum structure (though its `E_1`-coalgebra structure does not lift to `E_2`).
2. **Categorification of Classical Sah Hopf Algebra (`Theorem B` / `cor:hopf_alg_struct_agree`):**
   On `\pi_0`, `S` recovers Sah's commutative Hopf algebra `\bigoplus_{n >= 0} P_tilde(S^{n-1})` with multiplication induced by spherical join (`S^{n_1-1} * S^{n_2-1} = S^{n_1+n_2-1}`) and comultiplication induced by the generalized Dehn invariant.
3. **Free Polynomial Subalgebra & Nonvanishing `K_{2n}(P^{S^{2k+1}}_{O(2k+2)})` (`Theorem C` / `cor:nonzero_subalg`):**
   Since `\widetilde{K}_{2r}(S^1) \cong \Lambda^{2r+1}(R/Q)` consists of primitive classes in bidegree `(m, n) = (2r, 2)`, Milnor-Moore implies `\bigoplus_{m,n >= 0} K_tilde_m(P^{S^{n-1}}_{O(n)}) \otimes Q` contains the free polynomial algebra `P(\bigoplus_{r >= 0} \Lambda^{2r+1}(R/Q)[2r, 2])`. Consequently, every reduced even higher spherical scissors congruence `K`-group `K_tilde_{2p}(P^{S^{2k+1}}_{O(2k+2)})` is nonzero for all `p, k >= 0`.

## Verification Artifacts

- `verify_klang_malkiewich_sah_hopf_algebra.py`: Zero-float stdlib Python check verifying (1) exact bigraded dimension Hilbert series of `P(\bigoplus_{r>=0} \Lambda^{2r+1}(Q^D)[2r, 2])` against integer-partition multisets matching Figure `cor:nonzero_subalg` up to `(4, 6)` and higher `(2p, 2(k+1))`, and (2) exact cocommutative primitive Hopf algebra identities (`(\Delta \otimes id)\Delta = (id \otimes \Delta)\Delta`, join-product compatibility, and antipode involution `S^2 = id` with `\mu(S \otimes id)\Delta = \eta \epsilon`) on primitive generators `x \in [2r, 2]`.
- `KlangMalkiewichSahHopfAlgebra.lean`: Lean 4.36.0 formalization of 20 spherical-join dimension `n_1 + n_2`, bigraded `(2p, 2k+2)` parity, and exterior-power poset identities (`-DwarningAsError=true`, `0 omega`, `0 bad axioms`).
