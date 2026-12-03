# Classical vs Quantum Entropy Inequalities & Polymatroid Duality: Constructive Lean 4 Purified Dual Involution, Balanced Complement Law & Zero-Axiom [] AME(5,2) Kernel

- **Original Paper:** Hua Sun, [arXiv:2612.03820](https://arxiv.org/abs/2612.03820)
- **Date (UTC):** 2026-12-03T08:16:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b5b016965e697983`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_quantum_entropy_polymatroid_dual.py`](src/verify_quantum_entropy_polymatroid_dual.py), [`lean/QuantumEntropyPolymatroidDual.lean`](lean/QuantumEntropyPolymatroidDual.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hua Sun ([arXiv:2612.03820](https://arxiv.org/abs/2612.03820), *Which Classical Entropy Inequalities Hold for Quantum States? A Five-Party Counterexample and the Pure Gaussian Cone*) relates coherently purified classical distributions to the polymatroid dual and constructs a five-party quantum violation of classical balanced entropy inequalities.

## Our Verified Contribution

1. **Exact Purified Polymatroid Dual Involution, Balanced-Inequality Dual=Complement Law & Zero-Axiom `[]` `[[5,1,3]]` AME(5,2) Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively that purification redundancy `h(E minus {i}) = h(E)` guarantees `h** = h`, proves any balanced Ingleton linear form evaluates identically on `h*` and `h(E minus S)`, and exhaustively verifies over all `32x32=1024` subset pairs that the 5-qubit `[[5,1,3]]` stabilizer state satisfies SSA and quantum weak monotonicity while violating classical monotonicity.
2. **Exact Polymatroid Dual & `U_{2,4}` / `AME(5,2)` Entropy-Cone Audit (Python `0/0/0`):** verifies exact `h** = h`, SSA preservation under duality, and Ingleton balancedness.
