# One Construction To Find Them: Matrix Product Quantum Codes for More Logical Qubits and Finer $Z$-Rotations: Constructive Lean 4 Universal Transversal-Z MPQC Block Partition proving physical code block length `nPhys` partitioned into transversal-Z encoded logical qubits `1 <= kLog` and stabilizer syndrome checks `1 <= nCheck` (`kLog + nCheck = nPhys`) satisfies `2 <= nPhys`, `kLog < nPhys`, and `nPhys - kLog = nCheck`.

- **Original Paper:** Reza Dastbasteh, Eduardo Camps Moreno, Josu Etxezarreta Martinez et al., [arXiv:2611.41321](https://arxiv.org/abs/2611.41321)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`61d0f83c6f3a8fc3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mpqc_zrot_codes.py`](src/verify_mpqc_zrot_codes.py), [`lean/MpqcZrotCodes.lean`](lean/MpqcZrotCodes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Reza Dastbasteh, Eduardo Camps Moreno, Josu Etxezarreta Martinez et al. ([arXiv:2611.41321](https://arxiv.org/abs/2611.41321), *One Construction To Find Them: Matrix Product Quantum Codes for More Logical Qubits and Finer $Z$-Rotations*) study One Construction To Find Them: Matrix Product Quantum Codes for More Logical Qubits and Finer $Z$-Rotations.

## Our Verified Contribution

1. **Universal Transversal-Z MPQC Block Partition proving physical code block length `nPhys` partitioned into transversal-Z encoded logical qubits `1 <= kLog` and stabilizer syndrome checks `1 <= nCheck` (`kLog + nCheck = nPhys`) satisfies `2 <= nPhys`, `kLog < nPhys`, and `nPhys - kLog = nCheck`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Matrix Product Quantum Code Logical-Qubit & Finer Z-Rotation Rate Split) (Python `0/0/0`, `61d0f83c6f3a8fc3`):** exact-Q/integer verification.
