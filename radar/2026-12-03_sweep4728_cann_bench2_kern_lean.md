# Sweep #4728 — CANN Bench 2: Evolving a Hardware-Anchored Kernel Benchmark to the Frontier: Constructive Lean 4 Universal Roofline-Headroom Conservation proving achieved throughput plus headroom `pAch + pGap = pRoof` enforces `pAch <= pRoof ∧ pRoof - pAch = pGap` (`arXiv:2612.04382`)

- **Date (UTC):** 2026-12-04T18:58:13Z
- **Original author(s):** Jiasheng Li, Xue-Jian Gao, Deng Pan, Junyi Fan, Xinxian Chen, Yueming Su, Dongxu Wang, Yiming Jiao, Zhi Yan, Jiawei Liu, Zhenyu Chen, Lingchao Zheng, Jun Li, Yuwei Fan ([arXiv:2612.04382](https://arxiv.org/abs/2612.04382))
- **Contribution:** `contributions/2026-12-04_cann-bench2-kern-lean` (#4582)
- **Verification:** Python `0/0/0` (`43490cb14c70f62f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Roofline-Headroom Conservation proving achieved throughput plus headroom `pAch + pGap = pRoof` enforces `pAch <= pRoof ∧ pRoof - pAch = pGap` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (CANN Bench 2 Hardware-Anchored Kernel Roofline Efficiency Conservation) (`0/0/0`):** exact arithmetic audit (`43490cb14c70f62f`).
