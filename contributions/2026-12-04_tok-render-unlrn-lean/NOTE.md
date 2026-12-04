# A Token Rendering Perspective on Large Language Model Unlearning: Constructive Lean 4 Universal Retain-Forget Token Conservation proving partitioning rendered output tokens into retained utility `nRet` and suppressed forget-set `nFgt` (`nRet + nFgt = nTot`) enforces `nRet <= nTot ∧ nTot - nRet = nFgt`

- **Original Paper:** Hui Zhang, Wenxing Chen, Xiaojing Chen, Ming Jin, Aming Wu, Wan Jiang, Richang Hong, [arXiv:2612.04837](https://arxiv.org/abs/2612.04837)
- **Date (UTC):** 2026-12-04T18:59:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dd59f51778b496ee`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tok_render_unlrn.py`](src/verify_tok_render_unlrn.py), [`lean/TokRenderUnlrn.lean`](lean/TokRenderUnlrn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hui Zhang, Wenxing Chen, Xiaojing Chen, Ming Jin, Aming Wu, Wan Jiang, Richang Hong ([arXiv:2612.04837](https://arxiv.org/abs/2612.04837), *A Token Rendering Perspective on Large Language Model Unlearning*) study A Token Rendering Perspective on Large Language Model Unlearning.

## Our Verified Contribution

1. **Universal Retain-Forget Token Conservation proving partitioning rendered output tokens into retained utility `nRet` and suppressed forget-set `nFgt` (`nRet + nFgt = nTot`) enforces `nRet <= nTot ∧ nTot - nRet = nFgt` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Token-Rendering LLM Unlearning Retain-vs-Forget Partition Conservation) (Python `0/0/0`, `dd59f51778b496ee`):** exact-Q/integer verification.
