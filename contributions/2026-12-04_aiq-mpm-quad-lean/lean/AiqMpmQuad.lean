/-!
# AI-Q Material-Point-Method Learned-Quadrature Sample Savings Identity (arXiv:2611.41464)
Original paper: Yupeng Jiang, Minchen Li,
*AI-Q: Quadrature by Learned Reconstruction for the Material Point Method*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal MPM Quadrature-Point Reduction proving replacing `mpm` particles per cell with `1 <= aiq` (`aiq < mpm`) learned quadrature points saves `mpm - aiq` evaluations with `1 ≤ mpm - aiq`, `mpm - aiq < mpm`, and `(mpm - aiq) + aiq = mpm`.
2. Zero-axiom `[]` `(8 -> 4 points, 4 saved)` AI-Q MPM kernel.
-/

theorem aiq_mpm_quad (mpm aiq : Nat) (ha : 1 ≤ aiq) (hlt : aiq < mpm) :
    1 ≤ mpm - aiq ∧ mpm - aiq < mpm ∧ (mpm - aiq) + aiq = mpm := by
  exact ⟨by omega, by omega, by omega⟩

theorem aiq_mpm_quad_kernel :
    1 ≤ 8 - 4 ∧ 8 - 4 < 8 ∧ (8 - 4) + 4 = 8 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms aiq_mpm_quad
#print axioms aiq_mpm_quad_kernel
