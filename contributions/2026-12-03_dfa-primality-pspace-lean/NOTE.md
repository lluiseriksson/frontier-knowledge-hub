# From synchronization to primality testing - DFA Primality Is PSPACE-Hard: Constructive Lean 4 ALL 3/3 Zero-Axiom [] Universal Intersection-Prime Non-Decomposability & Sync-Into-Subset Monotonicity

- **Original Paper:** Jakub Ruszil, [arXiv:2612.03938](https://arxiv.org/abs/2612.03938)
- **Date (UTC):** 2026-12-03T17:02:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`88fee09182359939`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**)
- **Files:** [`src/verify_dfa_primality_pspace.py`](src/verify_dfa_primality_pspace.py), [`lean/DfaPrimalityPspace.lean`](lean/DfaPrimalityPspace.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jakub Ruszil ([arXiv:2612.03938](https://arxiv.org/abs/2612.03938), *From synchronization to primality testing - DFA Primality Is PSPACE-Hard*) reduce binary Sync-Into-Subset to deciding whether a DFA is prime with respect to language intersection.

## Our Verified Contribution

1. **ALL 3/3 Zero-Axiom [] Universal Intersection-Prime Non-Decomposability & Sync-Into-Subset Monotonicity (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact Finite-Language Coatom Primality & Composite Witness Audit (Python `0/0/0`, `88fee09182359939`):** exact-Q/integer verification.
