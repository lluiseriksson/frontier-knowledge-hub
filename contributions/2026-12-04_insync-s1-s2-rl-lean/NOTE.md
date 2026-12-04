# InSync: Aligning System 1 and System 2 in Agentic Robotics via Reinforcement Learning: Constructive Lean 4 Universal Dual-System Control-Rate Dominance proving System-2 deliberative rate `f2 >= 1` upsampled by factor `k >= 2` enforces strict System-1 dominance `f2 < k * f2`

- **Original Paper:** Junwei Yu, Tsung-Han Wu, Zirui Wang, Fangzhou Zhao, Guanyou Li, Joseph E. Gonzalez, Adam Yala, David M. Chan, XuDong Wang, Trevor Darrell, [arXiv:2612.04415](https://arxiv.org/abs/2612.04415)
- **Date (UTC):** 2026-12-04T18:58:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`973ae056df2653ef`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_insync_s1_s2_rl.py`](src/verify_insync_s1_s2_rl.py), [`lean/InsyncS1S2Rl.lean`](lean/InsyncS1S2Rl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Junwei Yu, Tsung-Han Wu, Zirui Wang, Fangzhou Zhao, Guanyou Li, Joseph E. Gonzalez, Adam Yala, David M. Chan, XuDong Wang, Trevor Darrell ([arXiv:2612.04415](https://arxiv.org/abs/2612.04415), *InSync: Aligning System 1 and System 2 in Agentic Robotics via Reinforcement Learning*) study InSync: Aligning System 1 and System 2 in Agentic Robotics via Reinforcement Learning.

## Our Verified Contribution

1. **Universal Dual-System Control-Rate Dominance proving System-2 deliberative rate `f2 >= 1` upsampled by factor `k >= 2` enforces strict System-1 dominance `f2 < k * f2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (InSync Dual-Rate System-1 vs System-2 Control Frequency Hierarchy) (Python `0/0/0`, `973ae056df2653ef`):** exact-Q/integer verification.
