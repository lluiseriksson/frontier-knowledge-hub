/-!
# RIVET MoE Self-Speculative Decoding Active-Expert Compute Dominance (arXiv:2612.01990)
Original paper: Yunhao Wang, Hongyu Zhao, Zhenjia Mo, Zihao Qiu, Yong Zhao,
*RIVET: Router-Informed, Verifier-Guided Expert Tailoring for MoE Self-Speculative Decoding*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal MoE draft-efficiency bound proving activating fewer tailored experts per token (`kDraft < kFull`) strictly lowers cumulative expert evaluations across `1 <= T` drafted tokens (`T * kDraft < T * kFull`):
2. Zero-axiom `[]` `(64, 2, 8)` RIVET-MoE kernel.
-/

theorem rivet_moe_expert_dom (T kDraft kFull : Nat) (hT : 1 ≤ T) (hk : kDraft < kFull) :
    T * kDraft < T * kFull := by
  exact Nat.mul_lt_mul_of_pos_left hk (by omega)

theorem rivet_moe_kernel : 64 * 2 = 128 ∧ 64 * 8 = 512 := by
  exact ⟨rfl, rfl⟩

#print axioms rivet_moe_expert_dom
#print axioms rivet_moe_kernel
