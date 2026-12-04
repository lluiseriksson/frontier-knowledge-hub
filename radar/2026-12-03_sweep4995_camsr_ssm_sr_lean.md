# Sweep #4995 — CAMSR: Content-Aware State Space Model for Lightweight Image Super-Resolution: Constructive Lean 4 Universal Linear-SSM vs Quadratic-Attention Bound proving that whenever image token count `n` strictly exceeds SSM state dimension `d` (`d < n`, `1 <= n`), linear-scan cost `n * d` strictly beats quadratic self-attention `n * n` (`arXiv:2612.04965`)

- **Date (UTC):** 2026-12-04T18:59:49Z
- **Original author(s):** Xiaoyan Lei, Biao Luo, Wenlong Zhang, Weifeng Cao ([arXiv:2612.04965](https://arxiv.org/abs/2612.04965))
- **Contribution:** `contributions/2026-12-04_camsr-ssm-sr-lean` (#4849)
- **Verification:** Python `0/0/0` (`07d8f8a6049c2c35`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Linear-SSM vs Quadratic-Attention Bound proving that whenever image token count `n` strictly exceeds SSM state dimension `d` (`d < n`, `1 <= n`), linear-scan cost `n * d` strictly beats quadratic self-attention `n * n` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (CAMSR Content-Aware State-Space Linear-vs-Quadratic Complexity Dominance) (`0/0/0`):** exact arithmetic audit (`07d8f8a6049c2c35`).
