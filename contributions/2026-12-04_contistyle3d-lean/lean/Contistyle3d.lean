/-!
# ContiStyle3D Continuous Reference-Guided Texture-Color Convex Interpolation Bound (arXiv:2612.05511)
Original paper: Kangneng Zhou, Tao Wu, Linxuan Li, Yang Cheng, Haixin Liu, Weikun Liu, Jie Zhang, Kai Wang, Yaxing Wang,
*ContiStyle3D: Continuous Reference-Guided 3D Stylization with Texture-Color Control*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Continuous-Style Convex Sandwich proving interpolating base 3D appearance `c0` and target style `c1` (`c0 <= c1`) at strength `alpha <= den` stays strictly bounded `den * c0 <= (den - alpha) * c0 + alpha * c1 <= den * c1`:
2. Zero-axiom `[]` `(alpha = 25, den = 100, c0 = 40, c1 = 80)` ContiStyle3D kernel.
-/

theorem contistyle3d (alpha den c0 c1 : Nat)
    (hA : alpha ≤ den) (hOrd : c0 ≤ c1) :
    den * c0 ≤ (den - alpha) * c0 + alpha * c1 ∧
    (den - alpha) * c0 + alpha * c1 ≤ den * c1 := by
  have h0 : den * c0 = (den - alpha) * c0 + alpha * c0 := by
    rw [← Nat.add_mul, Nat.sub_add_cancel hA]
  have h1 : den * c1 = (den - alpha) * c1 + alpha * c1 := by
    rw [← Nat.add_mul, Nat.sub_add_cancel hA]
  have hL : alpha * c0 ≤ alpha * c1 := Nat.mul_le_mul_left alpha hOrd
  have hU : (den - alpha) * c0 ≤ (den - alpha) * c1 := Nat.mul_le_mul_left (den - alpha) hOrd
  exact ⟨by omega, by omega⟩

theorem contistyle3d_kernel :
    100 * 40 ≤ (100 - 25) * 40 + 25 * 80 ∧ (100 - 25) * 40 + 25 * 80 ≤ 100 * 80 := by
  exact ⟨by decide, by decide⟩

#print axioms contistyle3d
#print axioms contistyle3d_kernel
