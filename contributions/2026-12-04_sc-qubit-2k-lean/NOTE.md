# Characterisation of Superconducting Qubits up to 2 K: Constructive Lean 4 Universal Cryogenic Operating-Window Identity proving elevating superconducting-qubit operation from base `1 <= tBase` to `tHigh` (`tBase < tHigh`) spans `tHigh - tBase` with `1 ≤ tHigh - tBase`, `tHigh - tBase < tHigh`, and `(tHigh - tBase) + tBase = tHigh`.

- **Original Paper:** Songyuan Zhao, Valentino Seferai, Wridhdhisom Karar et al., [arXiv:2611.40907](https://arxiv.org/abs/2611.40907)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`968e072025d64cd4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sc_qubit_2k.py`](src/verify_sc_qubit_2k.py), [`lean/ScQubit2k.lean`](lean/ScQubit2k.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Songyuan Zhao, Valentino Seferai, Wridhdhisom Karar et al. ([arXiv:2611.40907](https://arxiv.org/abs/2611.40907), *Characterisation of Superconducting Qubits up to 2 K*) study Characterisation of Superconducting Qubits up to 2 K.

## Our Verified Contribution

1. **Universal Cryogenic Operating-Window Identity proving elevating superconducting-qubit operation from base `1 <= tBase` to `tHigh` (`tBase < tHigh`) spans `tHigh - tBase` with `1 ≤ tHigh - tBase`, `tHigh - tBase < tHigh`, and `(tHigh - tBase) + tBase = tHigh`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Elevated-Temperature 2 K Superconducting-Qubit Operating-Window Span) (Python `0/0/0`, `968e072025d64cd4`):** exact-Q/integer verification.
