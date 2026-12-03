# Composition Index of Ghost Ideals: Constructive Lean 4 Categorical Two-Sided Ideal Closure, Test-Family Contravariance & Ideal-Power Nilpotency Bounds

- **Original Paper:** Yunze Lu, Sihao Ma & XiaoLin Danny Shi, [arXiv:2612.02429](https://arxiv.org/abs/2612.02429)
- **Date (UTC):** 2026-12-03T01:47:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`66e4e07c2ff70fee`), Lean 4.36.0 `2/2` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_ghost_ideal_comp_index.py`](src/verify_ghost_ideal_comp_index.py), [`lean/GhostIdealCompIndex.lean`](lean/GhostIdealCompIndex.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yunze Lu, Sihao Ma, and XiaoLin Danny Shi ([arXiv:2612.02429](https://arxiv.org/abs/2612.02429), *Composition index of ghost ideals for compact Lie groups*) study the composition index `CompIndex(I)` = `min{n >= 1 : I^n = 0}` (`def:composition-index`) of ghost ideals associated to test object families in triangulated / equivariant stable homotopy categories.

## Our Verified Contribution

1. **Constructive (`2/2`, `0 Classical.choice`, `1` axiom-free) Categorical Ghost-Ideal & Composition-Index Algebra (Lean 4):** Over ANY category with zero morphisms `CatZero Obj`, proves with **ZERO axioms (`[]`)** that for every test family `T`, `GhostIdeal C T` is a two-sided categorical ideal and satisfies contravariant monotonicity `T1 <= T2 -> I_{T2} <= I_{T1}`; AND proves (`[propext]`, `0 Classical.choice`) that inductive `n`-fold power ideals `IdealPow C I n` satisfy inclusion monotonicity `I <= J -> I^n <= J^n`, descending chain `I^{n+1} <= I^n`, nilpotency stability `I^n = 0 -> forall k, I^{n+k} = 0`, AND contravariant composition-index monotonicity `T1 <= T2 -> I_{T1}^n = 0 -> I_{T2}^n = 0`!
2. **1,092-Check Flag-Category Ghost Ideal & Exact Index Audit (Python `0/0/0`):** Audits two-sided ideal closure across `UT_n(F_2)` (`n = 2..6`), computing exact composition indices `ci = n` and strict sub-ideal indices `sub = ceil(n/2)`.
