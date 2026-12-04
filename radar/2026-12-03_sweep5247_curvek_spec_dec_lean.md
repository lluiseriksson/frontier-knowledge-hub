# Sweep #5247 — CurveK: Throughput-Curve Estimation for Batched Speculative Decoding: Constructive Lean 4 Universal Batched-Throughput Monotonicity proving scaling batch size `b1 <= b2` and accepted tokens per step `a1 <= a2` monotonically boosts emitted tokens per verification pass `b1 * a1 <= b2 * a2` (`arXiv:2612.05252`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Guanghui Wang, Ting Ma, Zhiyong Yang, Zitai Wang, Meizhen Liu, Jinfeng Li, Longtao Huang, Hui Xue, Haiwen Hong, Qianqian Xu, Qingming Huang ([arXiv:2612.05252](https://arxiv.org/abs/2612.05252))
- **Contribution:** `contributions/2026-12-04_curvek-spec-dec-lean` (#5083)
- **Verification:** Python `0/0/0` (`32fc99b2c7cd0c6a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Batched-Throughput Monotonicity proving scaling batch size `b1 <= b2` and accepted tokens per step `a1 <= a2` monotonically boosts emitted tokens per verification pass `b1 * a1 <= b2 * a2` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (CurveK Batched Speculative-Decoding Throughput Monotonicity Bound) (`0/0/0`):** exact arithmetic audit (`32fc99b2c7cd0c6a`).
