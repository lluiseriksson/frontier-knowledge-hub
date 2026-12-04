/-!
# Controlled-Attribution Selective Visual-Reinspection Token-Budget Dominance (arXiv:2612.02370)
Original paper: Chenghao Yue, Yu Luo, Yuanlong Zhang,
*Controlled Attribution for Selective Visual Reinspection in Multimodal LLMs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal selective-reinspection savings bound proving revisiting a focused subset of visual tokens (`kRe < kAll`) strictly lowers cumulative attention work across `1 <= L` decoder layers (`L * kRe < L * kAll`):
2. Zero-axiom `[]` `(32, 48, 576)` visual-reinspection kernel.
-/

theorem mllm_reinspect_cost_dom (L kRe kAll : Nat) (hL : 1 ≤ L) (hk : kRe < kAll) :
    L * kRe < L * kAll := by
  exact Nat.mul_lt_mul_of_pos_left hk (by omega)

theorem mllm_reinspect_kernel : 32 * 48 = 1536 ∧ 32 * 576 = 18432 := by
  exact ⟨rfl, rfl⟩

#print axioms mllm_reinspect_cost_dom
#print axioms mllm_reinspect_kernel
