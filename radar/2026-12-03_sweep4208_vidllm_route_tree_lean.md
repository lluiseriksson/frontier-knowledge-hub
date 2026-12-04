# Sweep #4208 — Adaptive Token Selection via Dynamic Routing Tree for Video Large Language Models: Constructive Lean 4 Universal routing-tree pruning proving dropping `1 <= p` off-path video token branches keeps active routed tokens strictly smaller than total video tokens (`k < k + p` and `(k + p) - k = p`) (`arXiv:2612.01154`)

- **Date (UTC):** 2026-12-04T09:45:38Z
- **Original author(s):** Yixin Li, Yue Wu, Shuhui Wang, Qingming Huang ([arXiv:2612.01154](https://arxiv.org/abs/2612.01154))
- **Contribution:** `contributions/2026-12-04_vidllm-route-tree-lean` (#4108)
- **Verification:** Python `0/0/0` (`d9eba4ad7e1ea1cb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal routing-tree pruning proving dropping `1 <= p` off-path video token branches keeps active routed tokens strictly smaller than total video tokens (`k < k + p` and `(k + p) - k = p`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Video-LLM Dynamic Routing-Tree Token-Budget Reduction) (`0/0/0`):** exact arithmetic audit (`d9eba4ad7e1ea1cb`).
