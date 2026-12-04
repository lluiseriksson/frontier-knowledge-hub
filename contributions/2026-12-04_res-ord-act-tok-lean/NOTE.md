# Residual Ordered Action Tokenization: Constructive Lean 4 Universal coarse-to-fine quantization proving summing coarse action bits `b0` with successive ordered residual levels `b1, b2` preserves exact action-token bitrate associatively (`(b0 + b1) + b2 = b0 + (b1 + b2)`)

- **Original Paper:** Kai Zhao, Zhixing Yang, Qihua Wu, Yaying Lei, Pudu He, Haoran Jiang, [arXiv:2612.00919](https://arxiv.org/abs/2612.00919)
- **Date (UTC):** 2026-12-04T12:05:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a4e2bda2a287cf34`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_res_ord_act_tok.py`](src/verify_res_ord_act_tok.py), [`lean/ResOrdActTok.lean`](lean/ResOrdActTok.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kai Zhao, Zhixing Yang, Qihua Wu, Yaying Lei, Pudu He, Haoran Jiang ([arXiv:2612.00919](https://arxiv.org/abs/2612.00919), *Residual Ordered Action Tokenization*) study Residual Ordered Action Tokenization.

## Our Verified Contribution

1. **Universal coarse-to-fine quantization proving summing coarse action bits `b0` with successive ordered residual levels `b1, b2` preserves exact action-token bitrate associatively (`(b0 + b1) + b2 = b0 + (b1 + b2)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Residual Ordered Action-Tokenization Coarse-to-Fine Bit Associativity) (Python `0/0/0`, `a4e2bda2a287cf34`):** exact-Q/integer verification.
