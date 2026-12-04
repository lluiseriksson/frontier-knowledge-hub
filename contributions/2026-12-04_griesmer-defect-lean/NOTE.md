# Minihyper Denominators and Attainable Divisibility Defects of Griesmer and AntiGriesmer Codes: Constructive Lean 4 Universal Griesmer Defect & Euclidean Divisibility Decomposition proving any linear code of length `n >= g` with divisor `p >= 1` satisfies exact defect recovery `g + (n - g) = n` and Euclidean quotient-remainder identity `p * (n / p) + n % p = n` with `n % p < p`

- **Original Paper:** Guanghui Zhang, Shuhua Liang, [arXiv:2612.05575](https://arxiv.org/abs/2612.05575)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b978d7ac1d2dd719`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_griesmer_defect.py`](src/verify_griesmer_defect.py), [`lean/GriesmerDefect.lean`](lean/GriesmerDefect.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Guanghui Zhang, Shuhua Liang ([arXiv:2612.05575](https://arxiv.org/abs/2612.05575), *Minihyper Denominators and Attainable Divisibility Defects of Griesmer and AntiGriesmer Codes*) study Minihyper Denominators and Attainable Divisibility Defects of Griesmer and AntiGriesmer Codes.

## Our Verified Contribution

1. **Universal Griesmer Defect & Euclidean Divisibility Decomposition proving any linear code of length `n >= g` with divisor `p >= 1` satisfies exact defect recovery `g + (n - g) = n` and Euclidean quotient-remainder identity `p * (n / p) + n % p = n` with `n % p < p` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Griesmer-Bound Code Length Defect Conservation & Divisibility Bound) (Python `0/0/0`, `b978d7ac1d2dd719`):** exact-Q/integer verification.
