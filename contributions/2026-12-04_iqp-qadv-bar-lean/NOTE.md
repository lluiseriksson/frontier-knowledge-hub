# Raising the Bar for IQP-based Experimental Quantum Advantage: Constructive Lean 4 Universal IQP state-space doubling law proving adding one qubit strictly doubles output-bitstring space (`2 ^ (n + 1) = 2 * 2 ^ n` and `2 ^ n < 2 ^ (n + 1)`)

- **Original Paper:** Mario Ponce, Afrad Basheer, Martin Leib, Tom Krüger, Wolfgang Mauerer, Olli Hirviniemi, [arXiv:2612.00268](https://arxiv.org/abs/2612.00268)
- **Date (UTC):** 2026-12-04T07:17:39Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0f7b26e07d4d751e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_iqp_qadv_bar.py`](src/verify_iqp_qadv_bar.py), [`lean/IqpQadvBar.lean`](lean/IqpQadvBar.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mario Ponce, Afrad Basheer, Martin Leib, Tom Krüger, Wolfgang Mauerer, Olli Hirviniemi ([arXiv:2612.00268](https://arxiv.org/abs/2612.00268), *Raising the Bar for IQP-based Experimental Quantum Advantage*) study Raising the Bar for IQP-based Experimental Quantum Advantage.

## Our Verified Contribution

1. **Universal IQP state-space doubling law proving adding one qubit strictly doubles output-bitstring space (`2 ^ (n + 1) = 2 * 2 ^ n` and `2 ^ n < 2 ^ (n + 1)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (IQP Quantum-Advantage Hilbert-Space Exponential-Doubling Law) (Python `0/0/0`, `0f7b26e07d4d751e`):** exact-Q/integer verification.
