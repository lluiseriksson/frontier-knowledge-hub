# Dynamic Processing During Generation: Quality Checking and Rewind in the LLM Inference Server: Constructive Lean 4 Universal rewind-reuse speedup proving rewinding to a verified prefix `1 <= p` and regenerating `r` tokens after `b` bad tokens strictly saves tokens over full restart (`p + b + r < (p + b) + (p + r)`)

- **Original Paper:** Liwei Zhang, Xinguang Xiao, Mochen Guan, ZhiMing Tong, Linzhe Li, [arXiv:2612.00779](https://arxiv.org/abs/2612.00779)
- **Date (UTC):** 2026-12-04T12:05:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8f86f62447c400c6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_llm_rewind_token.py`](src/verify_llm_rewind_token.py), [`lean/LlmRewindToken.lean`](lean/LlmRewindToken.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Liwei Zhang, Xinguang Xiao, Mochen Guan, ZhiMing Tong, Linzhe Li ([arXiv:2612.00779](https://arxiv.org/abs/2612.00779), *Dynamic Processing During Generation: Quality Checking and Rewind in the LLM Inference Server*) study Dynamic Processing During Generation: Quality Checking and Rewind in the LLM Inference Server.

## Our Verified Contribution

1. **Universal rewind-reuse speedup proving rewinding to a verified prefix `1 <= p` and regenerating `r` tokens after `b` bad tokens strictly saves tokens over full restart (`p + b + r < (p + b) + (p + r)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LLM Inference-Server Prefix-Rewind vs Full-Restart Token Dominance) (Python `0/0/0`, `8f86f62447c400c6`):** exact-Q/integer verification.
