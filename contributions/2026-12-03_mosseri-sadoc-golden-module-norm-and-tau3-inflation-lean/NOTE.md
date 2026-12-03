# Mosseri-Sadoc Tiles in the Golden Module Z[tau]: Constructive Lean 4 Universal Z[tau] Norm Multiplicativity & 2 Zero-Axiom [] tau^3-Inflation Matrix & tau^{-2} Density Kernels

- **Original Paper:** Miguel E. Perez Ibarra & Jaziel Flores Rodriguez, [arXiv:2612.04278](https://arxiv.org/abs/2612.04278)
- **Date (UTC):** 2026-12-03T07:03:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`73cee351819c6519`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_mosseri_sadoc_golden_module.py`](src/verify_mosseri_sadoc_golden_module.py), [`lean/MosseriSadocGoldenModule.lean`](lean/MosseriSadocGoldenModule.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Miguel E. Perez Ibarra and Jaziel Flores Rodriguez ([arXiv:2612.04278](https://arxiv.org/abs/2612.04278), *The Mosseri-Sadoc tiles in the golden module: every inflation rule, an inflation matrix without a tiling, and dodecahedra that fill `tau^{-2}` of space*) classify all `Z[tau]`-module dissections behind the 4x4 icosahedral golden inflation matrix and construct dodecahedral packings of volume density `tau^{-2}`.

## Our Verified Contribution

1. **Universal `Z[tau]` Norm Multiplicativity & 2 Zero-Axiom `[]` `tau^3`-Inflation Matrix & `tau^{-2}`-Density Kernels (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal norm multiplicativity `N(x * y) = N(x) * N(y)` for `N(a + b*tau) = a^2 + a*b - b^2` across ALL `x, y in Z[tau]`; (b) **ZERO-AXIOM `[]`** exact `Z[tau]` verification of `tau^3 = 1 + 2*tau` (norm `-1`), `tau^{-2} = 2 - tau`, the 2x2 golden-rhombohedra unimodular inflation matrix `M_2 = [[3,2],[2,1]]`, and a 4x4 integer inflation matrix `M_4` with exact Perron-Frobenius eigenvector `(1, tau, tau^2, tau^3)` for eigenvalue `tau^3`; and (c) **ZERO-AXIOM `[]`** exact rational bracket `0.381966 < tau^{-2} < 0.381967` via `2236066^2 < 5*10^{12} < 2236068^2`.
2. **Exact `Z[tau]` Power-Tower `n = -10..10`, Characteristic Polynomial & 4x4 Inflation Audit (Python `0/0/0`):** Verifies `N(tau^n) = (-1)^n` for `n = -10..10`, `(tau^3)^2 - 4*tau^3 - 1 = 0`, and exact `M_2`/`M_4` eigenvector equations.
