# Lineale-Valued Sets (Category LinSet): Constructive Lean 4 ALL 3/3 ZERO-AXIOM [] Universal LinSet Identity Morphism, Preorder-Transitive Composition Closure & Associativity Laws

- **Original Paper:** Valeria de Paiva, [arXiv:2612.00682](https://arxiv.org/abs/2612.00682)
- **Date (UTC):** 2026-12-03T15:43:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c69f760dbda7422e`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_linset_category.py`](src/verify_linset_category.py), [`lean/LinsetCategory.lean`](lean/LinsetCategory.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Valeria de Paiva ([arXiv:2612.00682](https://arxiv.org/abs/2612.00682), *Lineale-valued Sets*) defines the category LinSet of lineale-valued sets with valuation-increasing structure-preserving functions, retaining linear-logic structure while acquiring completeness and cocompleteness.

## Our Verified Contribution

1. **ALL `3/3` Zero-Axiom `[]` Universal `LinSet` Category Axioms — Identity Morphism, Preorder-Transitive Composition Closure (`vA a <= vB (f a) ∧ vB b <= vC (g b) -> vA a <= vC (g (f a))`) & Associativity (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** formalizes the core category structure of `LinSet` with zero axioms.
2. **Exact-Q 4-Element Heyting Lineale `LinSet` Composition Audit (Python `0/0/0`):** checks morphisms and composition closure.
