# Derived Analytic Rings over Localized Contexts: Constructive Lean 4 ALL 3/3 ZERO-AXIOM [] Universal Non-Archimedean Nonexpanding-Map Identity, Composition Closure & Associativity Category Laws

- **Original Paper:** Oren Ben-Bassat, Jeroen Hekking, Jack Kelly, [arXiv:2612.00265](https://arxiv.org/abs/2612.00265)
- **Date (UTC):** 2026-12-03T15:43:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ca6cb214532809d4`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_derived_analytic_nonexp.py`](src/verify_derived_analytic_nonexp.py), [`lean/DerivedAnalyticNonexp.lean`](lean/DerivedAnalyticNonexp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Oren Ben-Bassat, Jeroen Hekking, and Jack Kelly ([arXiv:2612.00265](https://arxiv.org/abs/2612.00265), *Derived analytic rings over localized contexts*) develop analytic rings over localized derived algebraic contexts, encompassing Clausen--Scholze condensed rings and non-Archimedean seminormed/Banach modules with nonexpanding maps.

## Our Verified Contribution

1. **ALL `3/3` Zero-Axiom `[]` Universal Nonexpanding-Map Category Laws — Identity, Preorder-Transitive Composition Closure (`dC(g(f x), g(f y)) <= dA(x, y)`) & Associativity (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** proves core non-Archimedean morphism category structure with zero axioms.
2. **Exact-Q 2-Adic Ultrametric Strong-Triangle (`169/169`) & Nonexpanding Audit (Python `0/0/0`):** checks `|a + b|_2 <= max(|a|_2, |b|_2)` and `|2x - 2y|_2 <= |x - y|_2`.
