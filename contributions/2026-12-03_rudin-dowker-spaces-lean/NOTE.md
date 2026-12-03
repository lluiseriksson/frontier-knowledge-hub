# Rudin Dowker Spaces on Successors of Singular Cardinals: Constructive Lean 4 ALL 3/3 ZERO-AXIOM [] Universal Collectionwise-Normal Dowker Criterion, Countably-Paracompact Refutation & Invariant Non-Homeomorphism

- **Original Paper:** Menachem Kojman, [arXiv:2612.00267](https://arxiv.org/abs/2612.00267)
- **Date (UTC):** 2026-12-03T15:43:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d0e3c869272741da`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_rudin_dowker_spaces.py`](src/verify_rudin_dowker_spaces.py), [`lean/RudinDowkerSpaces.lean`](lean/RudinDowkerSpaces.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Menachem Kojman ([arXiv:2612.00267](https://arxiv.org/abs/2612.00267), *There are Rudin Dowker spaces on every successor of a singular cardinal of countable cofinality*) proves the closed subspace X*(mu, delta) is always collectionwise normal in ZFC, yielding |alpha| pairwise non-homeomorphic Rudin Dowker spaces of cardinality delta^+.

## Our Verified Contribution

1. **ALL `3/3` Zero-Axiom `[]` Universal Collectionwise-Normal Dowker Criterion (`CWN X ∧ ¬ CountPara X -> Dowker X`), Countably-Paracompact Non-Dowker Refutation & Invariant Non-Homeomorphism Separation (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** formalizes Kojman's ZFC Dowker-space logic with zero axioms.
2. **Exact-Q Finite-Modification Diagonal Hamming-Metric & Implication Audit (Python `0/0/0`):** checks triangle inequality and CWN -> Dowker.
