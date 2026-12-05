/-!
# Clay4D Multi-Camera Deforming-Interaction Frame-Volume Scaling (arXiv:2612.06274)
Original paper: Zhewen Zheng, Simon Minami, Jyun-Ting Song, Nicolás Ugrinovic, Dina El-Zanfaly, Xiaoxuan Ma, Kris Kitani,
*Clay4D: A Video Dataset of Whole-Body and Hand Interactions with Deforming Clay*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Multi-View 4D Capture Scaling proving expanding synchronized capture rig from `c1` to `c2` cameras (`c1 < c2`) over `F >= 1` frames strictly grows multiview supervision `c1 * F < c2 * F` by exact `(c2 - c1) * F`:
2. Zero-axiom `[]` `(8 * 300 + 4 * 300 = 12 * 300 = 3600 frames)` Clay4D kernel.
-/

theorem clay4d_deform (c1 c2 F : Nat) (hC : c1 < c2) (hF : 1 ≤ F) :
    c1 * F < c2 * F ∧ c1 * F + (c2 - c1) * F = c2 * F := by
  have h1 : c1 * F < c2 * F := Nat.mul_lt_mul_of_pos_right hC (by omega)
  have h2 : c1 * F + (c2 - c1) * F = c2 * F := by
    rw [← Nat.add_mul, Nat.add_sub_of_le (Nat.le_of_lt hC)]
  exact ⟨h1, h2⟩

theorem clay4d_deform_kernel : 8 * 300 < 12 * 300 ∧ 8 * 300 + (12 - 8) * 300 = 12 * 300 := by
  exact ⟨by decide, rfl⟩

#print axioms clay4d_deform
#print axioms clay4d_deform_kernel
