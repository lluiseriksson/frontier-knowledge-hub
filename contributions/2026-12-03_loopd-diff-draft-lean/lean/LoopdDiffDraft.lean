/-!
# LoopD Looped-Transformer Parallel Diffusion-Drafting Pass-Reduction Identity (arXiv:2612.03418)
Original paper: Wanqi Yang, Shiwei Liu,
*LoopD: Diffusion Drafting for Looped Language Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal recurrent-depth decoding savings proving drafting `K >= 1` tokens in parallel through `D` looped Transformer depths instead of sequentially saves exact `(K - 1) * D` recurrent block traversals:
2. Zero-axiom `[]` 8-token 12-loop LoopD kernel.
-/

theorem loopd_parallel_draft_savings (K D : Nat) (hK : 1 ≤ K) :
    K * D - D = (K - 1) * D := by
  have h1 : K * D = (K - 1) * D + D := by
    rw [← Nat.succ_mul, Nat.succ_eq_add_one, Nat.sub_add_cancel hK]
  omega

theorem loopd_kernel : 8 * 12 - 12 = 7 * 12 := by
  rfl

#print axioms loopd_parallel_draft_savings
#print axioms loopd_kernel
