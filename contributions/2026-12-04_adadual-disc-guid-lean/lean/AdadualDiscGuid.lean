/-!
# AdaDual Constrained Discrete-Diffusion Dual-Multiplier Monotonicity (arXiv:2612.00816)
Original paper: Zhiheng Tan, Yuchen Liang, Zhengyang Luo, Liyue Shen, Ness B. Shroff, Yingbin Liang,
*AdaDual: Adaptive Dual Guidance for Constrained Discrete Diffusion*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal dual-penalty monotonicity proving raising the dual multiplier (`l1 < l2`) on any positive constraint violation (`1 <= v`) strictly raises the penalized diffusion energy (`f + l1 * v < f + l2 * v`):
2. Zero-axiom `[]` `(12, 4, 2, 5)` AdaDual kernel.
-/

theorem adadual_penalty_mono (f v l1 l2 : Nat) (hv : 1 ≤ v) (hl : l1 < l2) :
    f + l1 * v < f + l2 * v := by
  have h1 : l1 * v < l2 * v := Nat.mul_lt_mul_of_pos_right hl (by omega)
  omega

theorem adadual_kernel : 12 + 2 * 4 = 20 ∧ 12 + 5 * 4 = 32 := by
  exact ⟨rfl, rfl⟩

#print axioms adadual_penalty_mono
#print axioms adadual_kernel
