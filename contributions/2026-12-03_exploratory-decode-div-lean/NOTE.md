# Exploratory Decoding: Navigating Continuous Behavioral Spaces for Diverse Open-Ended LLM Generation: Constructive Lean 4 Universal 3-sample diversity identity proving `3 * ((x1-x2)^2 + (x2-x3)^2 + (x3-x1)^2) = (3*x1 - S)^2 + (3*x2 - S)^2 + (3*x3 - S)^2` (`S = x1 + x2 + x3`), vanishing iff homogeneous collapse `x1 = x2 = x3`

- **Original Paper:** Kaihua Tang, Ziqing Xia, Ruijie Rao, Jinggang Zhuo, Xindong Ding, Ling Fan, [arXiv:2612.03587](https://arxiv.org/abs/2612.03587)
- **Date (UTC):** 2026-12-04T02:34:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`aef02737dde4d069`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_exploratory_decode_div.py`](src/verify_exploratory_decode_div.py), [`lean/ExploratoryDecodeDiv.lean`](lean/ExploratoryDecodeDiv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kaihua Tang, Ziqing Xia, Ruijie Rao, Jinggang Zhuo, Xindong Ding, Ling Fan ([arXiv:2612.03587](https://arxiv.org/abs/2612.03587), *Exploratory Decoding: Navigating Continuous Behavioral Spaces for Diverse Open-Ended LLM Generation*) study Exploratory Decoding: Navigating Continuous Behavioral Spaces for Diverse Open-Ended LLM Generation.

## Our Verified Contribution

1. **Universal 3-sample diversity identity proving `3 * ((x1-x2)^2 + (x2-x3)^2 + (x3-x1)^2) = (3*x1 - S)^2 + (3*x2 - S)^2 + (3*x3 - S)^2` (`S = x1 + x2 + x3`), vanishing iff homogeneous collapse `x1 = x2 = x3` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Exploratory Decoding Pairwise-Dispersion Variance Identity) (Python `0/0/0`, `aef02737dde4d069`):** exact-Q/integer verification.
