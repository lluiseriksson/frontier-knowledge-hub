# PENNe: Enabling Quantum-Mechanical Accuracy at Biomolecular Scale: Constructive Lean 4 Universal conservative harmonic-bond energy & force theorem (`E = k * (x - x0)²`, `F = -k * (x - x0)`)

- **Original Paper:** Sebastian Dick, Peter Skopp, Alexander G. Donchev, Michael Bergdorf, Abhijit Raman et al., [arXiv:2612.04288](https://arxiv.org/abs/2612.04288)
- **Date (UTC):** 2026-12-03T22:40:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d8e4686b45d55107`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_penne_harmonic_bond.py`](src/verify_penne_harmonic_bond.py), [`lean/PenneHarmonicBond.lean`](lean/PenneHarmonicBond.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sebastian Dick, Peter Skopp, Alexander G. Donchev, Michael Bergdorf, Abhijit Raman et al. ([arXiv:2612.04288](https://arxiv.org/abs/2612.04288), *PENNe: Enabling Quantum-Mechanical Accuracy at Biomolecular Scale*) study PENNe: Enabling Quantum-Mechanical Accuracy at Biomolecular Scale.

## Our Verified Contribution

1. **Universal conservative harmonic-bond energy & force theorem (`E = k * (x - x0)²`, `F = -k * (x - x0)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (`PENNe` Biomolecular Potentials: Harmonic Equilibrium & Restoring-Force Antisymmetry) (Python `0/0/0`, `d8e4686b45d55107`):** exact-Q/integer verification.
