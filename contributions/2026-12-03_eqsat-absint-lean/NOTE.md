# Equality Saturation as an Abstract Interpretation: Constructive Lean 4 ALL 3/3 Zero-Axiom [] Universal Decreasing-Iteration Concretization, Sound Rewrite Invariance & E-Class Transitivity

- **Original Paper:** Russel Arbore, Alvin Cheung, Max Willsey, [arXiv:2612.00698](https://arxiv.org/abs/2612.00698)
- **Date (UTC):** 2026-12-03T17:02:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b8f1ef6cc374caa3`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**)
- **Files:** [`src/verify_eqsat_absint.py`](src/verify_eqsat_absint.py), [`lean/EqsatAbsint.lean`](lean/EqsatAbsint.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Russel Arbore, Alvin Cheung, Max Willsey ([arXiv:2612.00698](https://arxiv.org/abs/2612.00698), *Equality Saturation as an Abstract Interpretation*) formulate equality saturation as abstract interpretation over equality conjunctions with local decreasing rewrite iteration.

## Our Verified Contribution

1. **ALL 3/3 Zero-Axiom [] Universal Decreasing-Iteration Concretization, Sound Rewrite Invariance & E-Class Transitivity (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact Concrete-State Concretization Chain 27 > 9 > 3 Audit (Python `0/0/0`, `b8f1ef6cc374caa3`):** exact-Q/integer verification.
