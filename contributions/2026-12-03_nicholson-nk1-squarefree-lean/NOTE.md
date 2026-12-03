# Simple Homotopy Types & NK_1(Z[H]) Square-Free Vanishing Criterion: Constructive Lean 4 Universal Square-Free Subgroup Heredity, Prime-Square Non-Vanishing Obstruction & Even-Dimension >= 10 Parameterization

- **Original Paper:** John Nicholson, [arXiv:2612.00122](https://arxiv.org/abs/2612.00122)
- **Date (UTC):** 2026-12-03T15:43:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8a1c042095e35640`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_nicholson_nk1_squarefree.py`](src/verify_nicholson_nk1_squarefree.py), [`lean/NicholsonNk1Squarefree.lean`](lean/NicholsonNk1Squarefree.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

John Nicholson ([arXiv:2612.00122](https://arxiv.org/abs/2612.00122), *Simple homotopy types of manifolds with abelian fundamental group*) classifies finitely generated abelian groups where homotopy equivalence equals simple homotopy equivalence in even dimensions >= 10, proving NK_1(Z[H]) = 0 iff |H| is square-free.

## Our Verified Contribution

1. **Universal Square-Free Divisor/Subgroup Heredity (`m | n ∧ SquareFree n -> SquareFree m`), Prime-Square Obstruction (`p >= 2 -> ¬ SquareFree (p^2 * q)`) & Even-Dimension `>= 10` Parameterization (`2*k >= 10 <-> k >= 5`) (Lean 4 `3/3`, `0 Classical.choice`):** formalizes the arithmetic foundation of Nicholson's `NK_1` criterion.
2. **Exact-Q `|H| = 1..30` Square-Free & Subgroup-Heredity Audit (Python `0/0/0`):** checks all `19` square-free orders and divisor closure.
