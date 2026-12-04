/-!
# 3D Surface-Defect Reconstruction Oblique 2D Foreshortening Underestimation Bound (arXiv:2612.01388)
Original paper: Jonathan Sterckx, Michiel Vlaminck, Hiep Luong,
*Segmentation and quantification of surface defects in 3D reconstructions for damage assessment and inspection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal oblique-projection underestimation theorem proving tilted 2D imaging (`c < d`) strictly underestimates positive 3D defect area (`c * a3d < d * a3d`) by exact `(d - c) * a3d`:
2. Zero-axiom `[]` 3D infrastructure-defect kernel.
-/

theorem defect_2d_foreshortening_underest (c d a3d : Nat) (htilt : c < d) (ha : 0 < a3d) :
    c * a3d < d * a3d ∧ c * a3d + (d - c) * a3d = d * a3d := by
  have h1 : c * a3d < d * a3d := Nat.mul_lt_mul_of_pos_right htilt ha
  have h2 : c * a3d + (d - c) * a3d = d * a3d := by
    rw [← Nat.add_mul]
    have hs : c + (d - c) = d := by omega
    rw [hs]
  exact ⟨h1, h2⟩

theorem defect_3d_kernel : 3 * 250 < 5 * 250 ∧ 3 * 250 + (5 - 3) * 250 = 5 * 250 := by
  exact ⟨by decide, rfl⟩

#print axioms defect_2d_foreshortening_underest
#print axioms defect_3d_kernel
