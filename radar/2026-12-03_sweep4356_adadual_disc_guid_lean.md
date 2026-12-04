# Sweep #4356 — AdaDual: Adaptive Dual Guidance for Constrained Discrete Diffusion: Constructive Lean 4 Universal dual-penalty monotonicity proving raising the dual multiplier (`l1 < l2`) on any positive constraint violation (`1 <= v`) strictly raises the penalized diffusion energy (`f + l1 * v < f + l2 * v`) (`arXiv:2612.00816`)

- **Date (UTC):** 2026-12-04T12:05:41Z
- **Original author(s):** Zhiheng Tan, Yuchen Liang, Zhengyang Luo, Liyue Shen, Ness B. Shroff, Yingbin Liang ([arXiv:2612.00816](https://arxiv.org/abs/2612.00816))
- **Contribution:** `contributions/2026-12-04_adadual-disc-guid-lean` (#4253)
- **Verification:** Python `0/0/0` (`18b203bc7ed572a2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal dual-penalty monotonicity proving raising the dual multiplier (`l1 < l2`) on any positive constraint violation (`1 <= v`) strictly raises the penalized diffusion energy (`f + l1 * v < f + l2 * v`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (AdaDual Constrained Discrete-Diffusion Dual-Multiplier Monotonicity) (`0/0/0`):** exact arithmetic audit (`18b203bc7ed572a2`).
