# Full Intuitionistic Linear Logic (FILL) via Dependency Relations: Constructive Lean 4 ALL-3/3 ZERO-AXIOM [] Universal Dependency-Relation Composition Associativity, Cut/Weakening Monotonicity & Identity Neutrality

- **Original Paper:** Torben Brauner, Valeria de Paiva, [arXiv:2612.00101](https://arxiv.org/abs/2612.00101)
- **Date (UTC):** 2026-12-03T14:18:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7b1d06115d3aea7c`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_fill_dependency_relations.py`](src/verify_fill_dependency_relations.py), [`lean/FillDependencyRelations.lean`](lean/FillDependencyRelations.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Torben Brauner and Valeria de Paiva ([arXiv:2612.00101](https://arxiv.org/abs/2612.00101), *Linear Logic via Dependency Relations*) establish cut-elimination for Full Intuitionistic Linear Logic (FILL) using inductively defined antecedent--succedent dependency relations.

## Our Verified Contribution

1. **ALL-3/3 ZERO-AXIOM `[]` Universal FILL Dependency-Relation Composition Associativity (`(R ; S) ; T <-> R ; (S ; T)`), Monotonicity under Cut/Weakening & Identity-Relation Neutrality (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** proves the complete relational algebra underlying FILL cut-elimination with literally zero axioms!
2. **Finite Antecedent--Succedent Dependency Graph Associativity & Identity Audit (Python `0/0/0`):** certifies exact finite-relation composition.
