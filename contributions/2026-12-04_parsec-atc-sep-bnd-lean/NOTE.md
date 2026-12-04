# PARSEC: An Agentic Harness for Air Traffic Control: Constructive Lean 4 Universal ATC separation safety proving maintaining aircraft separation `dSep` at or above regulatory minimum `dMin` (`dMin <= dSep`) guarantees exact non-negative buffer conservation (`dMin + (dSep - dMin) = dSep`)

- **Original Paper:** Arsyi Aziz, Seokbin Yoon, Alex Zongo, Iman Sharifi, Aarifah Ullah, Peng Wei, [arXiv:2612.00879](https://arxiv.org/abs/2612.00879)
- **Date (UTC):** 2026-12-04T12:05:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`550943271dce4a86`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_parsec_atc_sep_bnd.py`](src/verify_parsec_atc_sep_bnd.py), [`lean/ParsecAtcSepBnd.lean`](lean/ParsecAtcSepBnd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Arsyi Aziz, Seokbin Yoon, Alex Zongo, Iman Sharifi, Aarifah Ullah, Peng Wei ([arXiv:2612.00879](https://arxiv.org/abs/2612.00879), *PARSEC: An Agentic Harness for Air Traffic Control*) study PARSEC: An Agentic Harness for Air Traffic Control.

## Our Verified Contribution

1. **Universal ATC separation safety proving maintaining aircraft separation `dSep` at or above regulatory minimum `dMin` (`dMin <= dSep`) guarantees exact non-negative buffer conservation (`dMin + (dSep - dMin) = dSep`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PARSEC Air-Traffic-Control Minimum-Separation Safety Margin) (Python `0/0/0`, `550943271dce4a86`):** exact-Q/integer verification.
