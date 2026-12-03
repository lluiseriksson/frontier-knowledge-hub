# Preserving Optimizer Updates When Experts Move in MoE Training: Constructive Lean 4 Universal Exact-Accumulator GPU Migration Invariance & Split-Commutative Reduction Theorem

- **Original Paper:** Yanming Lai, Yi Qin, Yongxin Hu, Zeyue Wang, Kejin Lu et al., [arXiv:2612.01222](https://arxiv.org/abs/2612.01222)
- **Date (UTC):** 2026-12-03T17:03:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`001a8f5af942cb48`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Files:** [`src/verify_moe_expert_move_inv.py`](src/verify_moe_expert_move_inv.py), [`lean/MoeExpertMoveInv.lean`](lean/MoeExpertMoveInv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yanming Lai, Yi Qin, Yongxin Hu, Zeyue Wang, Kejin Lu et al. ([arXiv:2612.01222](https://arxiv.org/abs/2612.01222), *Preserving Optimizer Updates When Experts Move in MoE Training*) identify non-associative FP32 gradient-clipping norm drift when MoE experts migrate across GPUs and preserve deterministic updates.

## Our Verified Contribution

1. **Universal Exact-Accumulator GPU Migration Invariance & Split-Commutative Reduction Theorem (Lean 4 `4/4`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Partition-Invariant Squared Expert Gradient Norm Audit (Python `0/0/0`, `001a8f5af942cb48`):** exact-Q/integer verification.
