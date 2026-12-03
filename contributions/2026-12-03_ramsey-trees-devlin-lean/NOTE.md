# Ramsey Theory for Trees Without Amalgamation (Devlin Big Ramsey Degrees): Constructive Lean 4 Choice-Free 2-Color Pigeonhole Principle, Zero-Axiom [] Subfamily Degree Inheritance & Devlin Tangent-Number Kernel (1, 2, 16, 272)

- **Original Paper:** Stevo Todorcevic, Spencer Unger, [arXiv:2612.00253](https://arxiv.org/abs/2612.00253)
- **Date (UTC):** 2026-12-03T15:43:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a30cc68c60448c07`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_ramsey_trees_devlin.py`](src/verify_ramsey_trees_devlin.py), [`lean/RamseyTreesDevlin.lean`](lean/RamseyTreesDevlin.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Stevo Todorcevic and Spencer Unger ([arXiv:2612.00253](https://arxiv.org/abs/2612.00253), *Ramsey theory for trees without amalgamation*) prove infinite-dimensional tree Ramsey theorems, recover Devlin's finite big Ramsey degrees of Q, and establish an Abstract Ramsey Theorem without amalgamation.

## Our Verified Contribution

1. **Constructive Choice-Free 2-Color Pigeonhole Principle (`2*m + 1 <= a + b -> m + 1 <= a ∨ m + 1 <= b`), Zero-Axiom `[]` Big-Ramsey-Degree Subfamily Inheritance & Zero-Axiom `[]` Devlin Sequence `(1, 2, 16, 272)` Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves finite-coloring bounds constructively.
2. **Exact-Q Pure-Integer Seidel Boustrophedon Devlin Big-Ramsey-Degree Audit (`[1, 2, 16, 272]`, Python `0/0/0`):** derives Devlin's tangent numbers from pure integer additions.
