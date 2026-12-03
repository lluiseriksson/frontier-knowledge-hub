# Quantum Authentication vs Verification Queries: Constructive Lean 4 ALL 3/3 ZERO-AXIOM [] Universal Verification-Oracle Monotonicity, Strict-Separation Refutation & Constructive Witness

- **Original Paper:** Shaoquan Jiang, [arXiv:2612.00296](https://arxiv.org/abs/2612.00296)
- **Date (UTC):** 2026-12-03T15:43:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9b9a680a886b2124`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_quantum_auth_verif_sep.py`](src/verify_quantum_auth_verif_sep.py), [`lean/QuantumAuthVerifSep.lean`](lean/QuantumAuthVerifSep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shaoquan Jiang ([arXiv:2612.00296](https://arxiv.org/abs/2612.00296), *Quantum Authentication: Security against Authentication and Verification Queries*) proves a strict separation between no-verification-query and multi-verification-query quantum authentication security and proposes Auth-QFT-Auth.

## Our Verified Contribution

1. **ALL `3/3` Zero-Axiom `[]` Universal Verification-Query Monotonicity (`(∀ v, Sec v) -> Sec 0`), Strict-Separation Converse Refutation & Constructive Separation Witness (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** formalizes oracle-model hierarchy and separation with zero axioms.
2. **Exact-Q Oracle-Query Separation Audit (Python `0/0/0`):** checks `Auth-QFT-Auth` vs separated scheme.
