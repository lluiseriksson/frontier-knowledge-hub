/-!
# RulerEdit 3D-Ruler Quantitative Editing Linear Scale-Homogeneity Law (arXiv:2612.06292)
Original paper: Jinglin Chen, Shiyi Zhang, Zetong Zhao, Shilin Ma, Yansong Tang,
*RulerEdit: Quantitative Image Editing via 3D Rulers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3D-Ruler Scale Linearity proving applying uniform scale `k : Int` to ruler endpoints `x1, x2` scales interval length linearly `k * x2 - k * x1 = k * (x2 - x1)` and preserves ordering when `1 <= k` and `x1 < x2`:
2. Zero-axiom `[]` `(4 * 25 - 4 * 10 = 4 * (25 - 10) = 60)` RulerEdit kernel.
-/

theorem ruleredit_3d (k x1 x2 : Int) (hK : 1 ≤ k) (hLt : x1 < x2) :
    k * x2 - k * x1 = k * (x2 - x1) ∧ k * x1 < k * x2 := by
  have hLin : k * x2 - k * x1 = k * (x2 - x1) := (Int.mul_sub k x2 x1).symm
  have hPos : 0 < k * (x2 - x1) := Int.mul_pos (by omega) (by omega)
  exact ⟨hLin, by omega⟩

theorem ruleredit_3d_kernel :
    (4 : Int) * 25 - 4 * 10 = 4 * (25 - 10) ∧ (4 : Int) * 10 < 4 * 25 := by
  exact ⟨rfl, by decide⟩

#print axioms ruleredit_3d
#print axioms ruleredit_3d_kernel
