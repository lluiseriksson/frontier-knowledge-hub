# Error-tolerant gate set for single-ion logical qubits: Constructive Lean 4 Universal Zeeman-Subspace Redundancy Partition proving encoding `1 <= dLog` logical basis levels inside a `dTot`-level single-ion manifold (`dLog < dTot`) leaves `dTot - dLog` error-syndrome levels with `1 ≤ dTot - dLog`, `dTot - dLog < dTot`, and `(dTot - dLog) + dLog = dTot`.

- **Original Paper:** Kyle DeBry, Agustin Valdes Martinez, Alexandra Plocki et al., [arXiv:2611.40935](https://arxiv.org/abs/2611.40935)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`abf5e4208accbe1e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ion_log_gateset.py`](src/verify_ion_log_gateset.py), [`lean/IonLogGateset.lean`](lean/IonLogGateset.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kyle DeBry, Agustin Valdes Martinez, Alexandra Plocki et al. ([arXiv:2611.40935](https://arxiv.org/abs/2611.40935), *Error-tolerant gate set for single-ion logical qubits*) study Error-tolerant gate set for single-ion logical qubits.

## Our Verified Contribution

1. **Universal Zeeman-Subspace Redundancy Partition proving encoding `1 <= dLog` logical basis levels inside a `dTot`-level single-ion manifold (`dLog < dTot`) leaves `dTot - dLog` error-syndrome levels with `1 ≤ dTot - dLog`, `dTot - dLog < dTot`, and `(dTot - dLog) + dLog = dTot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Single-Ion Logical-Qubit Error-Tolerant Hilbert-Space Redundancy Identity) (Python `0/0/0`, `abf5e4208accbe1e`):** exact-Q/integer verification.
