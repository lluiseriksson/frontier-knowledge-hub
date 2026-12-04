# Sweep #4369 — Dynamic Processing During Generation: Quality Checking and Rewind in the LLM Inference Server: Constructive Lean 4 Universal rewind-reuse speedup proving rewinding to a verified prefix `1 <= p` and regenerating `r` tokens after `b` bad tokens strictly saves tokens over full restart (`p + b + r < (p + b) + (p + r)`) (`arXiv:2612.00779`)

- **Date (UTC):** 2026-12-04T12:05:43Z
- **Original author(s):** Liwei Zhang, Xinguang Xiao, Mochen Guan, ZhiMing Tong, Linzhe Li ([arXiv:2612.00779](https://arxiv.org/abs/2612.00779))
- **Contribution:** `contributions/2026-12-04_llm-rewind-token-lean` (#4266)
- **Verification:** Python `0/0/0` (`8f86f62447c400c6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal rewind-reuse speedup proving rewinding to a verified prefix `1 <= p` and regenerating `r` tokens after `b` bad tokens strictly saves tokens over full restart (`p + b + r < (p + b) + (p + r)`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (LLM Inference-Server Prefix-Rewind vs Full-Restart Token Dominance) (`0/0/0`):** exact arithmetic audit (`8f86f62447c400c6`).
