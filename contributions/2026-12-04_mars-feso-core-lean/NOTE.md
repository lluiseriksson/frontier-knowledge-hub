# The Fe-S-O ternary phase diagram and inner-core formation in Mars: Constructive Lean 4 Universal Fe-S-O Ternary Simplex Balance proving molar counts `xFe + xS + xO = tot` with oxygen content `1 <= xO` satisfy `xFe + xS < tot` and exact oxygen complement `tot - (xFe + xS) = xO`.

- **Original Paper:** Xiaowei Wang, Zepeng Wu, Chen Gao et al., [arXiv:2611.41206](https://arxiv.org/abs/2611.41206)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3ba70d3e995b47a9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mars_feso_core.py`](src/verify_mars_feso_core.py), [`lean/MarsFesoCore.lean`](lean/MarsFesoCore.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiaowei Wang, Zepeng Wu, Chen Gao et al. ([arXiv:2611.41206](https://arxiv.org/abs/2611.41206), *The Fe-S-O ternary phase diagram and inner-core formation in Mars*) study The Fe-S-O ternary phase diagram and inner-core formation in Mars.

## Our Verified Contribution

1. **Universal Fe-S-O Ternary Simplex Balance proving molar counts `xFe + xS + xO = tot` with oxygen content `1 <= xO` satisfy `xFe + xS < tot` and exact oxygen complement `tot - (xFe + xS) = xO`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Martian Inner-Core Fe-S-O Ternary-Simplex Molar-Composition Conservation) (Python `0/0/0`, `3ba70d3e995b47a9`):** exact-Q/integer verification.
