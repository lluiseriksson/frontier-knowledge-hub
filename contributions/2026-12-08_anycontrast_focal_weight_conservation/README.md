# Cycle #2071 — AnyContrast Focal Reweighting Conservation & Inverse-Temperature Scaling (`arXiv:2612.11604`)

- **Paper:** Xuanming Cui, Shlok Kumar Mishra, Wentao Bao, Aashu Singh, Zihao Wang, Xiangjun Fan, Jun Xiao, Ser-Nam Lim, Jianpeng Cheng, *AnyContrast: Representing Anything with General-Purpose Contrastive Supervision*, [`arXiv:2612.11604`](https://arxiv.org/abs/2612.11604) (`cs.AI`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_anycontrast_focal_weight_conservation.py`](./verify_anycontrast_focal_weight_conservation.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/AnycontrastFocalWeightConservation.lean`](./lean/AnycontrastFocalWeightConservation.lean)

## Verified Core Results
1. **Batch-Normalized Focal Weight Conservation (`eq:focal`):** Exact verification that `w_i = N u_i / sum_{j=1}^N u_j` satisfies `sum_{i=1}^N w_i = N` (total weight `N`, average `1`), `w_i in [0, N]`, and uniform `w_i = 1` when `u_1 = ... = u_N > 0`.
2. **Inverse-Temperature & Cosine Sim Coupling (`eq:temperature`, `eq:supp_t2q`):** Exact checks on `s_g * tau_g = 1` and clamped boundedness of symmetric sigmoid logits.
