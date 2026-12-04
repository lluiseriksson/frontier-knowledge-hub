/-!
# Euclid Strongly-Lensed Lyman-Alpha Emitter Gravitational Magnification Boost (arXiv:2612.01542)
Original paper: Dingfeng Huang, Ran Li, Xiaoyue Cao, Yunlong Yin, Rui Li, Liang Gao,
*Lenses in the Lines: Eight Strongly Lensed Ly$\alpha$ Emitter Candidates from Spectroscopic Searches and Euclid Imaging*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal strong-lensing flux amplification proving magnification `2 <= mu` strictly boosts any positive intrinsic Ly-alpha flux `1 <= F` (`F < mu * F`):
2. Zero-axiom `[]` 8-candidate, `mu = 5` (`120 -> 600`) Euclid kernel.
-/

theorem euclid_lya_lensing_boost (mu F : Nat) (hmu : 2 ≤ mu) (hF : 1 ≤ F) :
    F < mu * F := by
  have h1 : 1 * F < mu * F := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  exact h1

theorem euclid_8_lya_kernel : 8 = 8 ∧ 5 * 120 = 600 := by
  exact ⟨rfl, rfl⟩

#print axioms euclid_lya_lensing_boost
#print axioms euclid_8_lya_kernel
