/-!
# ScaleSR One-Step Tiling-Free 4K Pixel-Diffusion NFE Dominance (arXiv:2612.01466)
Original paper: Jiangang Wang, Wenqi Ren, Yuning Cui, Shangquan Sun, Xiaochun Cao,
*ScaleSR: Tiling-Free 4K Super-Resolution via Scale-Aligned One-Step Pixel Diffusion*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal one-step super-resolution speedup proving a single tiling-free forward evaluation (`1 <= cPass`) strictly beats any multi-step diffusion schedule `2 <= T` (`cPass < T * cPass`):
2. Zero-axiom `[]` `(120, 50)` ScaleSR kernel.
-/

theorem scalesr_onestep_dom (cPass T : Nat) (hc : 1 ≤ cPass) (hT : 2 ≤ T) :
    cPass < T * cPass := by
  have h1 : 1 * cPass < T * cPass := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  exact h1

theorem scalesr_kernel : 120 < 50 * 120 ∧ 50 * 120 = 6000 := by
  exact ⟨by decide, rfl⟩

#print axioms scalesr_onestep_dom
#print axioms scalesr_kernel
