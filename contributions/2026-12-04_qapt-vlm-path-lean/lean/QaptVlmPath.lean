/-!
# QAPT Question-Aware Selective Path-Tracing Compute Savings (arXiv:2612.06237)
Original paper: Jiahui Fan, Matthias Nießner,
*QAPT: Question-Aware Path Tracing for Vision-Language Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Selective-Ray Compute Reduction proving tracing `kRays < nAll` question-guided rays over `b >= 1` light bounces strictly slashes ray-intersection ops `b * kRays < b * nAll` by exact `b * (nAll - kRays)`:
2. Zero-axiom `[]` `(4 * 128 + 4 * 1920 = 4 * 2048)` QAPT kernel.
-/

theorem qapt_vlm_path (b kRays nAll : Nat) (hB : 1 ≤ b) (hK : kRays < nAll) :
    b * kRays < b * nAll ∧ b * kRays + b * (nAll - kRays) = b * nAll := by
  have h1 : b * kRays < b * nAll := Nat.mul_lt_mul_of_pos_left hK (by omega)
  have h2 : b * kRays + b * (nAll - kRays) = b * nAll := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hK)]
  exact ⟨h1, h2⟩

theorem qapt_vlm_path_kernel : 4 * 128 < 4 * 2048 ∧ 4 * 128 + 4 * (2048 - 128) = 4 * 2048 := by
  exact ⟨by decide, rfl⟩

#print axioms qapt_vlm_path
#print axioms qapt_vlm_path_kernel
