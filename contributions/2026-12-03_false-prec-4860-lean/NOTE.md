# Too Many Digits? A Test of False Precision in Language-Model Calculations: Constructive Lean 4 Universal false-precision criterion proving reporting `dRep > dSig` digits beyond measurement-justified significant figures produces `1 <= dRep - dSig` spurious digits (`dSig + (dRep - dSig) = dRep`)

- **Original Paper:** Abdullah Al Mamun, Justin Zhan, [arXiv:2612.02818](https://arxiv.org/abs/2612.02818)
- **Date (UTC):** 2026-12-04T04:51:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8aadd8fca59764df`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_false_prec_4860.py`](src/verify_false_prec_4860.py), [`lean/FalsePrec4860.lean`](lean/FalsePrec4860.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Abdullah Al Mamun, Justin Zhan ([arXiv:2612.02818](https://arxiv.org/abs/2612.02818), *Too Many Digits? A Test of False Precision in Language-Model Calculations*) study Too Many Digits? A Test of False Precision in Language-Model Calculations.

## Our Verified Contribution

1. **Universal false-precision criterion proving reporting `dRep > dSig` digits beyond measurement-justified significant figures produces `1 <= dRep - dSig` spurious digits (`dSig + (dRep - dSig) = dRep`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (False-Precision Significant-Figure Excess & 4,860-Response Grid Conservation) (Python `0/0/0`, `8aadd8fca59764df`):** exact-Q/integer verification.
