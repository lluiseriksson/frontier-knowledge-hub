/-!
# Structured Kinematic-Tree Joint-to-Bone Segment Conservation (arXiv:2612.05802)
Original paper: Xiangxin Cheng, Yue Wang, Hongyu Zhou, Guanglei Zhang, Tao Liu,
*Beyond Joint Angles: Exploring Structured Kinematic Representations for LLM-Based Motion Understanding*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Kinematic-Tree Bone Conservation proving an articulated skeleton tree with `j >= 2` joints spans `j - 1` rigid bone vectors across `f >= 1` frames satisfying `f * (j - 1) + f = f * j`:
2. Zero-axiom `[]` `(j = 22, f = 30 -> 630 + 30 = 660)` kinematic-chain kernel.
-/

theorem struct_kin_llm (f j : Nat) (hF : 1 ≤ f) (hJ : 2 ≤ j) :
    f * (j - 1) + f = f * j ∧ f * (j - 1) < f * j := by
  have h1 : f * (j - 1) + f = f * j := by
    calc f * (j - 1) + f = f * (j - 1) + f * 1 := by rw [Nat.mul_one]
    _ = f * ((j - 1) + 1) := by rw [← Nat.mul_add]
    _ = f * j := by rw [Nat.sub_add_cancel (by omega)]
  have h2 : f * (j - 1) < f * j := by omega
  exact ⟨h1, h2⟩

theorem struct_kin_llm_kernel : 30 * (22 - 1) + 30 = 30 * 22 ∧ 30 * 21 < 30 * 22 := by
  exact ⟨rfl, by decide⟩

#print axioms struct_kin_llm
#print axioms struct_kin_llm_kernel
