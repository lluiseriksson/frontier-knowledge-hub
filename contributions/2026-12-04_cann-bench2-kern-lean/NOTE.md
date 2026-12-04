# CANN Bench 2: Evolving a Hardware-Anchored Kernel Benchmark to the Frontier: Constructive Lean 4 Universal Roofline-Headroom Conservation proving achieved throughput plus headroom `pAch + pGap = pRoof` enforces `pAch <= pRoof ∧ pRoof - pAch = pGap`

- **Original Paper:** Jiasheng Li, Xue-Jian Gao, Deng Pan, Junyi Fan, Xinxian Chen, Yueming Su, Dongxu Wang, Yiming Jiao, Zhi Yan, Jiawei Liu, Zhenyu Chen, Lingchao Zheng, Jun Li, Yuwei Fan, [arXiv:2612.04382](https://arxiv.org/abs/2612.04382)
- **Date (UTC):** 2026-12-04T18:58:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`43490cb14c70f62f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cann_bench2_kern.py`](src/verify_cann_bench2_kern.py), [`lean/CannBench2Kern.lean`](lean/CannBench2Kern.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiasheng Li, Xue-Jian Gao, Deng Pan, Junyi Fan, Xinxian Chen, Yueming Su, Dongxu Wang, Yiming Jiao, Zhi Yan, Jiawei Liu, Zhenyu Chen, Lingchao Zheng, Jun Li, Yuwei Fan ([arXiv:2612.04382](https://arxiv.org/abs/2612.04382), *CANN Bench 2: Evolving a Hardware-Anchored Kernel Benchmark to the Frontier*) study CANN Bench 2: Evolving a Hardware-Anchored Kernel Benchmark to the Frontier.

## Our Verified Contribution

1. **Universal Roofline-Headroom Conservation proving achieved throughput plus headroom `pAch + pGap = pRoof` enforces `pAch <= pRoof ∧ pRoof - pAch = pGap` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CANN Bench 2 Hardware-Anchored Kernel Roofline Efficiency Conservation) (Python `0/0/0`, `43490cb14c70f62f`):** exact-Q/integer verification.
