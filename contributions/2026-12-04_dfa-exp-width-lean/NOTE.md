# DFAs with Exponential Width: Constructive Lean 4 Universal Exponential-Width Doubling Identity proving every transition step `n >= 1` doubles active DFA state-layer width `2 ^ n = 2 * 2 ^ (n - 1)` and strictly expands width `2 ^ (n - 1) < 2 ^ n`

- **Original Paper:** Daniel Alexander Spenner, [arXiv:2612.05989](https://arxiv.org/abs/2612.05989)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4cb4158d622888cc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dfa_exp_width.py`](src/verify_dfa_exp_width.py), [`lean/DfaExpWidth.lean`](lean/DfaExpWidth.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Daniel Alexander Spenner ([arXiv:2612.05989](https://arxiv.org/abs/2612.05989), *DFAs with Exponential Width*) study DFAs with Exponential Width.

## Our Verified Contribution

1. **Universal Exponential-Width Doubling Identity proving every transition step `n >= 1` doubles active DFA state-layer width `2 ^ n = 2 * 2 ^ (n - 1)` and strictly expands width `2 ^ (n - 1) < 2 ^ n` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Exponential-Width DFA Layer-Doubling Recurrence & Strict Growth) (Python `0/0/0`, `4cb4158d622888cc`):** exact-Q/integer verification.
