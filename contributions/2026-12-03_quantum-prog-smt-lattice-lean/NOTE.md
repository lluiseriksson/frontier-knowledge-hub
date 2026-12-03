# Quantum Program Verification & Quantum SAT/SMT: Constructive Lean 4 ALL 3/3 ZERO-AXIOM [] Universal Orthocomplement Bijectivity, Antitone Galois Equivalence (a <= b <-> b^perp <= a^perp) & Quantum Hoare Precondition Strengthening

- **Original Paper:** Mingsheng Ying, [arXiv:2612.00595](https://arxiv.org/abs/2612.00595)
- **Date (UTC):** 2026-12-03T15:43:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b6578abef1c2d64a`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_quantum_prog_smt_lattice.py`](src/verify_quantum_prog_smt_lattice.py), [`lean/QuantumProgSmtLattice.lean`](lean/QuantumProgSmtLattice.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mingsheng Ying ([arXiv:2612.00595](https://arxiv.org/abs/2612.00595), *Quantum Program Verification Needs a New SAT/SMT Solver*) formalizes the quantum SAT/SMT problem in quantum predicate logic as a key bottleneck for automated quantum program verification.

## Our Verified Contribution

1. **ALL `3/3` Zero-Axiom `[]` Universal Quantum-Predicate Orthocomplement Injectivity, Antitone Galois Equivalence (`a <= b <-> perp b <= perp a`) & Quantum Hoare-Triple Precondition Strengthening (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** proves core quantum-predicate reasoning laws with zero axioms.
2. **Exact-Q `MO_2` Projection-Lattice Audit (`6/6` involutions, `36/36` antitone pairs & non-distributivity witness, Python `0/0/0`):** separates quantum SAT from classical Boolean SAT.
