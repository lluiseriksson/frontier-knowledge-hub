# Derived Galois Representation Completion & Milnor $K$-Theory of Geometric Fields (arXiv:2611.15605)

- **Source:** Gunnar Carlsson and Roy Joshua, *Representation Theory and the Algebraic $K$-Theory of Geometric Fields*, [arXiv:2611.15605](https://arxiv.org/abs/2611.15605).
- **Domain:** Algebraic $K$-Theory & Galois Theory / Equivariant Spectra

## Core Technical Mechanism
1. **Derived Galois Completion Recovers Milnor $K$-Theory (`bigtheorem`):** For any characteristic-$0$ geometric field $F \supset k$ ($k$ algebraically closed) with absolute Galois group $G_F = \mathrm{Gal}(\overline{F}/F)$, derived completion of the non-Noetherian profinite representation ring $R[G_F] = \varinjlim R[G_F/N]$ at the mod-$\ell$ dimension augmentation $\rho: R[G_F] \to \mathbb{F}_\ell$ produces higher homotopy groups isomorphic to $\ell$-completed Milnor $K$-theory:
   $$\pi_i\!\left(R[G_F]^\wedge_{\mathbb{F}_\ell}\right) \cong K_i^M(F)^\wedge_\ell \qquad (i \ge 0),$$
   generalizing Kummer theory at $i = 1$ functorially across field extensions without appealing to motivic spectral sequences.
2. **Representational Assembly Equivalence (`nextbigtheorem`):** Lifting the discrete inclusion $k \hookrightarrow \overline{F}$ to pro-$G_F$-equivariant $K$-theory spectra yields weak equivalences after derived completion at the mod-$\ell$ Eilenberg--MacLane spectrum:
   $$\mathbf{K}(\mathrm{Spec}\,k, G_F)^\wedge_{\mathbb{F}_\ell} \xrightarrow{\sim} \mathbf{K}(\mathrm{Spec}\,\overline{F}, G_F)^\wedge_{\mathbb{F}_\ell} \xleftarrow{\sim} \mathbf{K}(\mathrm{Spec}\,F)^\wedge_\ell,$$
   reconstructing the Bousfield--Kan $\ell$-completed algebraic $K$-theory spectrum of $F$ purely from $G_F$-representations.
3. **Pro-$\ell$ Benchmark Homotopy Profiles (`sec:intro`):** In non-Noetherian derived completions, free abelian pro-$\ell$ groups $\mathbb{Z}_\ell^n$ yield exterior algebras $\pi_*(R[\mathbb{Z}_\ell^n]^\wedge_{\mathbb{F}_\ell}) \cong \Lambda^*_{\mathbb{Z}_\ell}(\mathbb{Z}_\ell^n)$ ($\mathrm{rk}\,\pi_i = \binom{n}{i}$, total $2^n$), whereas free pro-$\ell$ groups on $n$ generators vanish identically above degree $1$ ($\pi_0 = \mathbb{Z}_\ell$, $\pi_1 = \mathbb{Z}_\ell^n$, $\pi_i = 0$ for $i \ge 2$).
4. **Motivic Universal Space Context (`sec` `equivariantk`):** Resolves the failure of naive homotopy fixed points in the Quillen--Lichtenbaum program by replacing classical $EG$ / Atiyah--Segal completion with derived completions over pro-$G_F$-schemes built from $ku^\wedge_\ell$.

## Files
- `verify_galois_rep_ring_geometric_field_k.py`: zero-float exact verification of exterior-algebra derived homotopy ranks $\binom{n}{i}$ vs free pro-$\ell$ degree-$1$ truncation, Atiyah--Segal augmentation ideal $\dim \equiv 0 \pmod{\ell}$ on finite quotients ($C_m$, $S_3$, $D_4$), Milnor Steinberg/skew relations $\{a, 1-a\}=0$, and mod-$\ell$ dimension homomorphism multiplicativity.
- `GaloisRepRingGeometricFieldK.lean`: 20 kernel-checked theorems in Lean 4 (zero `omega`, zero bad axioms).
