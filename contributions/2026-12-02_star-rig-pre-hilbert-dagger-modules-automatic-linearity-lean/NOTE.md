# Positive Definite Kernels & Dagger Categories over *-Rigs: 100% Zero-Axiom Lean 4 Proofs of Prop 2.1, Prop 1-2 Automatic R-Linearity & Dagger-Category Laws Without Negatives

- **Original Paper:** Kenta Kojin, Hayato Saigo & Michio Seto, [arXiv:2612.01270](https://arxiv.org/abs/2612.01270)
- **Date (UTC):** 2026-12-03T01:47:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d596fd26e1bedaa8`), Lean 4.36.0 `3/3` (**3/3 ZERO AXIOMS `[]`**)
- **Files:** [`src/verify_star_rig_dagger_modules.py`](src/verify_star_rig_dagger_modules.py), [`lean/StarRigDaggerModules.lean`](lean/StarRigDaggerModules.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kenta Kojin, Hayato Saigo, and Michio Seto ([arXiv:2612.01270](https://arxiv.org/abs/2612.01270), *Positive Definite Kernels, Dagger Categories and Category Algebras*) develop semi-Hilbert and pre-Hilbert modules over a `^*`-rig `R` (without additive inverses!), proving `Proposition prop:2.1` (`<v' r, v> = r^* <v', v>`) and `Proposition prop:1-2` (every adjointable map `T : E -> F` between pre-Hilbert `R`-modules is automatically `R`-linear with unique adjoint `T^*`).

## Our Verified Contribution

1. **100% Zero-Axiom (`3/3 []`) Negation-Free `^*`-Rig Module & Dagger-Category Formalization (Lean 4):** Over ANY `^*`-rig `R` (requiring ZERO additive inverses!), proves `Proposition prop:2.1` (`<v' r, v> = r^* <v', v>` and left additivity), `Proposition prop:1-2` (automatic additivity `T(v+v') = Tv + Tv'`, automatic `R`-homogeneity `T(vr) = (Tv)r`, and uniqueness of `T^*`), AND all dagger-category laws (`id^* = id`, `(T^*)^* = T`, `(S o T)^* = T^* o S^*`, `(T1+T2)^* = T1^* + T2^*`) — all three with **ZERO axioms (`[]`)**!
2. **Noncommutative `M_2(Nat)` `^*`-Rig & Kolmogorov Positive-Definite Kernel Audit (Python `0/0/0`):** Audits `36` `^*`-rig laws, `216` `prop:2.1` checks, `432` `prop:1-2` & dagger-category checks over the negation-free noncommutative `^*`-rig `M_2(Nat)`, plus a `6x6` `M_2(Nat)`-valued Kolmogorov positive-definite kernel.
