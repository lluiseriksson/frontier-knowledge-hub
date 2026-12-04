# From Dilution to Alignment: Understanding and Mitigating Long-Context Safety Degradation: Constructive Lean 4 Universal safety-dilution monotonicity proving for fixed positive safety-instruction tokens `1 <= s` embedded in longer context (`nShort < nLong`), the rational safety concentration strictly drops (`s * nShort < s * nLong`)

- **Original Paper:** Jiyang Guan, Zhixuan Chu, Yong Xie, Jialing Tao, Hui Xue, Kui Ren, [arXiv:2612.01078](https://arxiv.org/abs/2612.01078)
- **Date (UTC):** 2026-12-04T12:05:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5534504e7d8721b8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_longctx_safe_dilute.py`](src/verify_longctx_safe_dilute.py), [`lean/LongctxSafeDilute.lean`](lean/LongctxSafeDilute.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiyang Guan, Zhixuan Chu, Yong Xie, Jialing Tao, Hui Xue, Kui Ren ([arXiv:2612.01078](https://arxiv.org/abs/2612.01078), *From Dilution to Alignment: Understanding and Mitigating Long-Context Safety Degradation*) study From Dilution to Alignment: Understanding and Mitigating Long-Context Safety Degradation.

## Our Verified Contribution

1. **Universal safety-dilution monotonicity proving for fixed positive safety-instruction tokens `1 <= s` embedded in longer context (`nShort < nLong`), the rational safety concentration strictly drops (`s * nShort < s * nLong`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Long-Context Safety-Signal Dilution Cross-Multiplication Law) (Python `0/0/0`, `5534504e7d8721b8`):** exact-Q/integer verification.
