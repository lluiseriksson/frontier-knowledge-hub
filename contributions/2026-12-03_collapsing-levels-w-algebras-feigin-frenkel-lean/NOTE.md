# Collapsing Levels of Hook-Type & Rectangular W-Algebras: Constructive Lean 4 Universal Principal W^k(sl_N) Collapsing Factorization, Feigin-Frenkel Symmetry & Zero-Axiom [] Minimal-Model Kernel

- **Original Paper:** Drazen Adamovic, Pierluigi Moseneder Frajria, Paolo Papi, [arXiv:2612.03991](https://arxiv.org/abs/2612.03991)
- **Date (UTC):** 2026-12-03T10:29:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a9641afd1ef2caeb`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_collapsing_levels_w_algebras.py`](src/verify_collapsing_levels_w_algebras.py), [`lean/CollapsingLevelsWAlgebras.lean`](lean/CollapsingLevelsWAlgebras.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Drazen Adamovic, Pierluigi Moseneder Frajria, and Paolo Papi ([arXiv:2612.03991](https://arxiv.org/abs/2612.03991), *On some conjectures about collapsing levels of hook-type and rectangular W-algebras*) resolve structural conjectures on collapsing levels of affine `W`-algebras.

## Our Verified Contribution

1. **Universal `W^k(sl_N, f_{prin})` Collapsing-Level Factorization `N(N+1)(p-q)^2 - pq = (Np - (N+1)q)((N+1)p - Nq)` (ALL `N`), Universal Feigin-Frenkel Symmetry & Zero-Axiom `[]` Virasoro Collapsing/Ising/Yang-Lee Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the exact universal collapsing roots `t = (N+1)/N` and dual `t' = N/(N+1)` for every `sl_N`, proves `t <-> 1/t` central-charge invariance, and certifies `c = 0, 1/2, -22/5` with zero axioms.
2. **`sl_2..sl_6` Feigin-Frenkel Duality, `sl_2..sl_{12}` Universal Collapsing Zeros & Sugawara Level-1 Audit (Python `0/0/0`):** certifies exact `c = 0` at both dual collapsing levels across `N = 2..12`.
