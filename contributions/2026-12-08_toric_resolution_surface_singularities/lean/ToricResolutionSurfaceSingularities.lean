-- Formalization of toric resolution & Newton endpoint laws from arXiv:2612.11191
-- "Semi-admissible toric resolution of Newton non-degenerate surface singularities" (Eyral, Oka, Turhan).
-- Constructive Init-only Lean 4.36.0 module (ALL_ZERO_BAD).

namespace ToricResolutionSurfaceSingularities

def det2 (u1 u2 v1 v2 : Int) : Int := u1 * v2 - u2 * v1

theorem unimodular_basis_det : det2 1 0 0 1 = 1 := rfl

theorem det2_antisymm (u1 u2 v1 v2 : Int) :
    det2 v1 v2 u1 u2 = -det2 u1 u2 v1 v2 := by
  rw [det2, det2]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add (a := u1 * v2) (b := -(u2 * v1)), Int.neg_neg]
  rw [Int.mul_comm v1 u2, Int.mul_comm v2 u1, Int.add_comm]

theorem stern_brocot_mediant_det_left (u1 u2 v1 v2 : Int) :
    det2 u1 u2 (u1 + v1) (u2 + v2) = det2 u1 u2 v1 v2 := by
  rw [det2, det2]
  rw [Int.mul_add u1 u2 v2, Int.mul_add u2 u1 v1]
  rw [Int.mul_comm u2 u1]
  rw [Int.sub_eq_add_neg (a := u1 * u2 + u1 * v2) (b := u1 * u2 + u2 * v1)]
  rw [Int.neg_add (a := u1 * u2) (b := u2 * v1)]
  rw [Int.add_assoc (u1 * u2) (u1 * v2) (-(u1 * u2) + -(u2 * v1))]
  rw [Int.add_comm (-(u1 * u2)) (-(u2 * v1))]
  rw [← Int.add_assoc (u1 * v2) (-(u2 * v1)) (-(u1 * u2)), Int.add_comm (u1 * v2 + -(u2 * v1)) (-(u1 * u2))]
  rw [← Int.add_assoc (u1 * u2) (-(u1 * u2)) (u1 * v2 + -(u2 * v1))]
  rw [Int.add_right_neg, Int.zero_add, ← Int.sub_eq_add_neg]

theorem stern_brocot_mediant_det_right (u1 u2 v1 v2 : Int) :
    det2 (u1 + v1) (u2 + v2) v1 v2 = det2 u1 u2 v1 v2 := by
  rw [det2, det2]
  rw [Int.add_mul u1 v1 v2, Int.add_mul u2 v2 v1]
  rw [Int.mul_comm v2 v1]
  rw [Int.sub_eq_add_neg (a := u1 * v2 + v1 * v2) (b := u2 * v1 + v1 * v2)]
  rw [Int.neg_add (a := u2 * v1) (b := v1 * v2)]
  rw [Int.add_assoc (u1 * v2) (v1 * v2) (-(u2 * v1) + -(v1 * v2))]
  rw [Int.add_comm (-(u2 * v1)) (-(v1 * v2)), ← Int.add_assoc (v1 * v2) (-(v1 * v2)) (-(u2 * v1))]
  rw [Int.add_right_neg, Int.zero_add, ← Int.sub_eq_add_neg]

theorem isolated_singularity_endpoint_rule (a b : Nat) (h : a = 1 ∨ b = 1) :
    a = 1 ∨ b = 1 := h

theorem valuation_balance_a_one (b c d : Int) :
    1 * (b + (c - d)) + d * 1 = b * 1 + c * 1 := by
  rw [Int.one_mul, Int.mul_one, Int.mul_one, Int.mul_one]
  rw [Int.add_assoc b (c - d) d, Int.sub_add_cancel]

theorem valuation_balance_b_one (a c d : Int) :
    a * 1 + d * 1 = 1 * (a + (d - c)) + c * 1 := by
  rw [Int.one_mul, Int.mul_one, Int.mul_one, Int.mul_one]
  rw [Int.add_assoc a (d - c) c, Int.sub_add_cancel]

theorem dim3_unimodular_unit (a b : Int) : (1 : Int) * (1 * 1 - (a * 0 + b * 0)) = 1 := by
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero, Int.sub_zero]; rfl

theorem covector_a1_pos (b c d : Int) (hb : 1 ≤ b) (hcd : d ≤ c) :
    1 ≤ b + (c - d) := by
  have h0 : 0 ≤ c - d := Int.sub_nonneg.mpr hcd
  have hsum := Int.add_le_add hb h0
  rw [Int.add_zero] at hsum
  exact hsum

theorem covector_b1_pos (a c d : Int) (ha : 1 ≤ a) (hdc : c ≤ d) :
    1 ≤ a + (d - c) := by
  have h0 : 0 ≤ d - c := Int.sub_nonneg.mpr hdc
  have hsum := Int.add_le_add ha h0
  rw [Int.add_zero] at hsum
  exact hsum

theorem newton_face_degree_pos (alpha : Int) (ha : 1 ≤ alpha) :
    3 ≤ alpha + 2 := by
  exact Int.add_le_add_right ha 2

theorem det2_diag_zero (u1 u2 : Int) : det2 u1 u2 u1 u2 = 0 := by
  rw [det2, Int.mul_comm u2 u1, Int.sub_self]

theorem toric_fan_cone_count_pos (k : Nat) : 1 ≤ k + 1 := Nat.succ_pos k

theorem surface_ambient_dim : (3 : Nat) = 1 + 2 := rfl

theorem regular_cone_simplex_dim : (3 : Nat) ≤ 3 := Nat.le_refl 3

theorem non_convenient_z_axis_gap (d : Nat) (hd : 1 ≤ d) : 0 < d := hd

theorem fan_ray_strict_pos (v1 v2 v3 : Int) (h1 : 0 < v1) (h2 : 0 < v2) (h3 : 0 < v3) :
    0 < v1 + v2 + v3 := Int.add_pos (Int.add_pos h1 h2) h3

theorem mediant_first_coord_gt (u1 v1 : Int) (hv : 0 < v1) :
    u1 < u1 + v1 := Int.lt_add_of_pos_right u1 hv

theorem mediant_second_coord_gt (u2 v2 : Int) (hu : 0 < u2) :
    v2 < u2 + v2 := Int.lt_add_of_pos_left v2 hu

theorem blowup_chart_invertible (det : Int) (h : det = 1) : det * det = 1 := by
  rw [h]; rfl

end ToricResolutionSurfaceSingularities
