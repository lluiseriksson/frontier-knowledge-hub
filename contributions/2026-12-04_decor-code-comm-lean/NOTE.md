# DECoR: Boosting Coding LLMs Through Disciplined and Scalable Code Pre-Training Data Comment Rewriting: Constructive Lean 4 Universal Comment-Rewrite Code-Invariance proving replacing comment tokens `cOld` with disciplined rewritten comments `cNew` while preserving executable code tokens `nCode` (`nCode + cOld = tOld`, `nCode + cNew = tNew`) strictly conserves `tNew - cNew = tOld - cOld`

- **Original Paper:** Haau-Sing Li, Ruizhe Jiang, Yongchi Zhao, Xiaosen Zheng, Man Ho Lam, Hongxin Li, Junhang Cheng, Tianyu Zheng, Jian Yang, Bryan Dai, [arXiv:2612.05203](https://arxiv.org/abs/2612.05203)
- **Date (UTC):** 2026-12-04T19:00:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`53971158f285eed3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_decor_code_comm.py`](src/verify_decor_code_comm.py), [`lean/DecorCodeComm.lean`](lean/DecorCodeComm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haau-Sing Li, Ruizhe Jiang, Yongchi Zhao, Xiaosen Zheng, Man Ho Lam, Hongxin Li, Junhang Cheng, Tianyu Zheng, Jian Yang, Bryan Dai ([arXiv:2612.05203](https://arxiv.org/abs/2612.05203), *DECoR: Boosting Coding LLMs Through Disciplined and Scalable Code Pre-Training Data Comment Rewriting*) study DECoR: Boosting Coding LLMs Through Disciplined and Scalable Code Pre-Training Data Comment Rewriting.

## Our Verified Contribution

1. **Universal Comment-Rewrite Code-Invariance proving replacing comment tokens `cOld` with disciplined rewritten comments `cNew` while preserving executable code tokens `nCode` (`nCode + cOld = tOld`, `nCode + cNew = tNew`) strictly conserves `tNew - cNew = tOld - cOld` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DECoR Code-Comment Rewriting Executable-Code Token Invariance) (Python `0/0/0`, `53971158f285eed3`):** exact-Q/integer verification.
