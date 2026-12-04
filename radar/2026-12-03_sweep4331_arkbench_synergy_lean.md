# Sweep #4331 — ArkBench: Can Agents Discover Synergy in Combinatorial Decision Spaces?: Constructive Lean 4 Universal super-additive synergy proving whenever combined decision value strictly beats additive solo values (`vA + vB < vAB`), combinatorial synergy surplus `vAB - (vA + vB)` is strictly positive (`1 <= vAB - (vA + vB)` and `(vA + vB) + (vAB - (vA + vB)) = vAB`) (`arXiv:2612.00888`)

- **Date (UTC):** 2026-12-04T12:05:36Z
- **Original author(s):** Tianai Sheng, Liangyu Li, Ruijia Feng, Peijia Hou, Yihua Lu, Haoxiang Xu ([arXiv:2612.00888](https://arxiv.org/abs/2612.00888))
- **Contribution:** `contributions/2026-12-04_arkbench-synergy-lean` (#4228)
- **Verification:** Python `0/0/0` (`396efc889b31e0b3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal super-additive synergy proving whenever combined decision value strictly beats additive solo values (`vA + vB < vAB`), combinatorial synergy surplus `vAB - (vA + vB)` is strictly positive (`1 <= vAB - (vA + vB)` and `(vA + vB) + (vAB - (vA + vB)) = vAB`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (ArkBench Combinatorial Super-Additive Synergy Surplus Bound) (`0/0/0`):** exact arithmetic audit (`396efc889b31e0b3`).
