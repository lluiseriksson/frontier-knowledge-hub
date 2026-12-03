# Pretty Good Measurement in Quantum Cosmology: Constructive Lean 4 Universal Pythagorean Gram Square-Root, PGM POVM Completeness & Zero-Axiom [] Exact-Q (3,4,5)/(5,12,13) Inverse-Sqrt Kernel

- **Original Paper:** Ben Freivogel, Alessandro Fumagalli & Michailangelos Pierratos, [arXiv:2612.00161](https://arxiv.org/abs/2612.00161)
- **Date (UTC):** 2026-12-03T07:03:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cb5ddbc927a41add`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_pgm_quantum_cosmology.py`](src/verify_pgm_quantum_cosmology.py), [`lean/PGMQuantumCosmology.lean`](lean/PGMQuantumCosmology.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ben Freivogel, Alessandro Fumagalli, and Michailangelos Pierratos ([arXiv:2612.00161](https://arxiv.org/abs/2612.00161), *A Pretty Good Measurement in Quantum Cosmology*) analyze probability normalization for the wavefunction of the universe when disconnected gravitational topologies render boundary states non-orthogonal, employing the Pretty Good Measurement (PGM).

## Our Verified Contribution

1. **Universal Pythagorean Gram Square-Root Identity, PGM Completeness `B * G * B = I` & Zero-Axiom `[]` Exact-`Q` PGM Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) for EVERY Pythagorean triple `a^2 + b^2 = r^2`, the non-orthogonal Gram matrix `G = [[r^2, 2ab], [2ab, r^2]]` has exact integer square root `S = [[a, b], [b, a]]` and exact square eigenvalues `(a +- b)^2`; (b) universal PGM POVM completeness `B*(A*A)*B = d^2 * I_2` whenever `B*A = A*B = d*I_2`; and (c) **ZERO-AXIOM `[]`** exact verification of `S^{-1/2} * S * S^{-1/2} = I_2` at overlaps `c = 24/25` and `c = 120/169`.
2. **4-Overlap Exact-`Q` PGM POVM & Naive-Born Over-Normalization Audit (Python `0/0/0`):** Verifies `E_0 + E_1 = I_2`, projector orthogonality `E_0 E_1 = 0`, `P(0)+P(1) = 1`, and naive Born excess `1 + c > 1` across 4 Pythagorean overlaps.
