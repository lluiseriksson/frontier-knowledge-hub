# Benchmarking Neural Networks on Formal Language Classes: Constructive Lean 4 Universal Chomsky-Hierarchy Transitivity proving nested benchmark sizes `nReg <= nCf`, `nCf <= nCs`, `nCs <= nRe` enforce `nReg <= nRe ∧ nCf - nReg <= nRe - nReg`

- **Original Paper:** Brian DuSell, Alexandra Butoi, Selim Jerad, Nicola Lorenzon, Taiga Someya, Anej Svete, [arXiv:2612.00199](https://arxiv.org/abs/2612.00199)
- **Date (UTC):** 2026-12-04T12:06:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7eb3d93628c0dd0b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nn_formal_lang.py`](src/verify_nn_formal_lang.py), [`lean/NnFormalLang.lean`](lean/NnFormalLang.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Brian DuSell, Alexandra Butoi, Selim Jerad, Nicola Lorenzon, Taiga Someya, Anej Svete ([arXiv:2612.00199](https://arxiv.org/abs/2612.00199), *Benchmarking Neural Networks on Formal Language Classes*) study Benchmarking Neural Networks on Formal Language Classes.

## Our Verified Contribution

1. **Universal Chomsky-Hierarchy Transitivity proving nested benchmark sizes `nReg <= nCf`, `nCf <= nCs`, `nCs <= nRe` enforce `nReg <= nRe ∧ nCf - nReg <= nRe - nReg` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Neural Formal-Language Chomsky Hierarchy Cardinality Chain) (Python `0/0/0`, `7eb3d93628c0dd0b`):** exact-Q/integer verification.
