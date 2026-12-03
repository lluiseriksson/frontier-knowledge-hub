# An Autonomous Power-of-Two-Choices Layer-4 Load Balancer for Programmable Switching ASICs: Constructive Lean 4 Universal P2C Strict Advantage Over Uniform Choice (2*min < l1+l2) & Peak-Load Stability

- **Original Paper:** Ting-Ching Hung, Chien Chen, Jyh-Cheng Chen, [arXiv:2612.01561](https://arxiv.org/abs/2612.01561)
- **Date (UTC):** 2026-12-03T17:03:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`52f969e522e2cfcd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_p2c_asic_lb.py`](src/verify_p2c_asic_lb.py), [`lean/P2cAsicLb.lean`](lean/P2cAsicLb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ting-Ching Hung, Chien Chen, Jyh-Cheng Chen ([arXiv:2612.01561](https://arxiv.org/abs/2612.01561), *An Autonomous Power-of-Two-Choices Layer-4 Load Balancer for Programmable Switching ASICs*) implement an autonomous line-rate Power-of-Two-Choices Layer-4 load balancer inside programmable switching ASICs.

## Our Verified Contribution

1. **Universal P2C Strict Advantage Over Uniform Choice (2*min < l1+l2) & Peak-Load Stability (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q P2C Imbalance Advantage & Max-Load Non-Increase Audit (Python `0/0/0`, `52f969e522e2cfcd`):** exact-Q/integer verification.
