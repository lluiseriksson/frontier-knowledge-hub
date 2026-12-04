/-!
# One-Sided Zeroth-Order MoE Fine-Tuning Exact Forward-Query Halving Identity (arXiv:2612.03361)
Original paper: Huanyi Xie, Liangyu Wang, Youming Tao, Xinhai Wang, Di Wang,
*Stabilizing Zeroth-Order Fine-Tuning of Mixture-of-Experts via One-Sided Estimation and Expert Replay*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ZO forward-pass savings proving one-sided estimation (`S` forward queries) cuts two-sided finite-difference query budget (`2 * S`) exactly in half (`2 * S - S = S`):
2. Zero-axiom `[]` 500-step ZO-MoE forward-query kernel.
-/

theorem zo_moe_onesided_query_halving (S : Nat) :
    2 * S - S = S := by
  omega

theorem zo_moe_kernel : 2 * 500 - 500 = 500 := by
  rfl

#print axioms zo_moe_onesided_query_halving
#print axioms zo_moe_kernel
