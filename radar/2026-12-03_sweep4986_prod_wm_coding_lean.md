# Sweep #4986 — Predict the Product, Not the Observation: Product-Level World Models for Coding Agents: Constructive Lean 4 Universal Product-vs-Observation Compression Bound proving replacing `nObs` raw terminal-trace tokens with compact product-state tokens `nProd` (`nProd + nSave = nObs`, `1 <= nSave`) strictly shrinks rollout footprint across `h >= 1` planning steps: `h * nProd < h * nObs` (`arXiv:2612.04946`)

- **Date (UTC):** 2026-12-04T18:59:45Z
- **Original author(s):** Qingyao Li, Xinyi Dai, Di Yin, Xing Sun, Weiwen Liu, Weinan Zhang, Yong Yu ([arXiv:2612.04946](https://arxiv.org/abs/2612.04946))
- **Contribution:** `contributions/2026-12-04_prod-wm-coding-lean` (#4840)
- **Verification:** Python `0/0/0` (`1e63fe8620e804f9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Product-vs-Observation Compression Bound proving replacing `nObs` raw terminal-trace tokens with compact product-state tokens `nProd` (`nProd + nSave = nObs`, `1 <= nSave`) strictly shrinks rollout footprint across `h >= 1` planning steps: `h * nProd < h * nObs` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Product-Level Coding World-Model State-Compression Savings Bound) (`0/0/0`):** exact arithmetic audit (`1e63fe8620e804f9`).
