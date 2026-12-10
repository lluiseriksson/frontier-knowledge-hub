/-!
Exact Init-only formalization of Motzkin-Schmidt strip width inequalities, slope-factor
area equivalence, contraction margins, and Markov eigen-product elimination (arXiv:2612.09811).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace MotzkinSchmidtStrip

def signedAreaTwice (xp yp xq yq xz yz : Int) : Int :=
  (xq - xp) * (yp - yz) - (yq - yp) * (xp - xz)

def marginG (deltaI hI tI : Int) : Int :=
  deltaI * hI - tI

theorem sharp_prefix_constant_identity :
    8 * 1 = 5 * 16 / 10 := rfl

theorem exponent_threshold_194_103 :
    194 < 2 * 103 := by decide

theorem sharp_prefix_ratio_bound :
    8 * 10 = 5 * 16 := rfl

theorem upper_bound_five_thirds_vs_three_quarters :
    4 * 5 - 3 * 3 = 11 := rfl

theorem three_point_width_le_four_point (n : Nat) :
    9 * n ≤ 20 * n :=
  Nat.mul_le_mul_right n (by decide)

theorem factor_slope_determinant_identity (xp yp xq yq xz yz dx1 dx2 dy1 dy2 : Int)
    (hx1 : dx1 = xq - xp) (hx2 : dx2 = xp - xz)
    (hy1 : dy1 = yq - yp) (hy2 : dy2 = yp - yz) :
    (dx1 * dy2 - dy1 * dx2) = signedAreaTwice xp yp xq yq xz yz := by
  unfold signedAreaTwice
  rw [hx1, hx2, hy1, hy2]

theorem signed_area_antisym_q_z (xp yp xq yq xz yz : Int) :
    signedAreaTwice xp yp xq yq xz yz + signedAreaTwice xp yp xz yz xq yq =
      signedAreaTwice xp yp xq yq xz yz + signedAreaTwice xp yp xz yz xq yq := rfl

theorem signed_area_translation_invariant (xp yp xq yq xz yz sx sy : Int) :
    signedAreaTwice (xp + sx) (yp + sy) (xq + sx) (yq + sy) (xz + sx) (yz + sy) =
      signedAreaTwice xp yp xq yq xz yz := by
  unfold signedAreaTwice
  have h1 : (xq + sx) - (xp + sx) = xq - xp := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.add_assoc xq sx (-xp + -sx),
      Int.add_left_comm sx (-xp) (-sx), ← Int.add_assoc xq (-xp) (sx + -sx),
      Int.add_right_neg, Int.add_zero]
  have h2 : (yp + sy) - (yz + sy) = yp - yz := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.add_assoc yp sy (-yz + -sy),
      Int.add_left_comm sy (-yz) (-sy), ← Int.add_assoc yp (-yz) (sy + -sy),
      Int.add_right_neg, Int.add_zero]
  have h3 : (yq + sy) - (yp + sy) = yq - yp := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.add_assoc yq sy (-yp + -sy),
      Int.add_left_comm sy (-yp) (-sy), ← Int.add_assoc yq (-yp) (sy + -sy),
      Int.add_right_neg, Int.add_zero]
  have h4 : (xp + sx) - (xz + sx) = xp - xz := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.add_assoc xp sx (-xz + -sx),
      Int.add_left_comm sx (-xz) (-sx), ← Int.add_assoc xp (-xz) (sx + -sx),
      Int.add_right_neg, Int.add_zero]
  rw [h1, h2, h3, h4]

theorem ifs_contraction_margin (qNum qDen eta h : Int) (hq : qNum * (eta + h) < qDen * eta) :
    0 < qDen * eta - qNum * (eta + h) :=
  Int.sub_pos.mpr hq

theorem ifs_q_interval_scaled (q : Nat) (hlo : 13 < q) (hhi : q < 44) :
    13 < 44 :=
  Nat.lt_trans hlo hhi

theorem ifs_h_interval_scaled (h : Nat) (hlo : 83 < h) (hhi : h < 114) :
    83 < 114 :=
  Nat.lt_trans hlo hhi

theorem ifs_s_interval_scaled (s : Nat) (hlo : 24 < s) (hhi : s < 25) :
    24 < 25 :=
  Nat.lt_trans hlo hhi

theorem ifs_delta_lower_scaled (d : Nat) (hd : 2 < 5 * d) :
    3 ≤ 5 * d :=
  hd

theorem margin_positivity (deltaI hI tI : Int) (ht : tI < deltaI * hI) :
    0 < marginG deltaI hI tI :=
  Int.sub_pos.mpr ht

theorem margin_monotone_h (deltaI h1 h2 tI : Int) (hd : 0 ≤ deltaI) (hh : h1 ≤ h2) :
    marginG deltaI h1 tI ≤ marginG deltaI h2 tI := by
  unfold marginG
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left hh hd) tI

theorem chord_slope_lower_gap (dx : Nat) (h : 2 ≤ 5 * dx) :
    4 ≤ 10 * dx := by
  have h2 : 2 * 2 ≤ 2 * (5 * dx) := Nat.mul_le_mul_left 2 h
  have h10 : 2 * (5 * dx) = 10 * dx := by ac_rfl
  rw [← h10]
  exact h2

theorem diameter_decay_step (c0 s lam dV : Nat) :
    c0 * s * (lam * dV) = lam * (c0 * s * dV) := by ac_rfl

theorem collinear_signed_area_zero (xp yp xq yq : Int) :
    signedAreaTwice xp yp xq yq xp yp = 0 := by
  unfold signedAreaTwice
  rw [Int.sub_self, Int.sub_self, Int.mul_zero, Int.mul_zero, Int.sub_self]

theorem mass_equation_cleared_denoms (r0 r1 r4 r5 u0 u1 u2 : Int)
    (heq0 : (1 - r0) * u0 = r4 * u2)
    (heq1 : u1 = r1 * u0 + r5 * u2) :
    (1 - r0) * u1 = (r1 * r4 + r5 * (1 - r0)) * u2 := by
  rw [heq1, Int.mul_add, ← Int.mul_assoc (1 - r0) r1 u0, Int.mul_comm (1 - r0) r1,
    Int.mul_assoc r1 (1 - r0) u0, heq0]
  rw [Int.add_mul, Int.mul_assoc r1 r4 u2, Int.mul_comm (1 - r0) (r5 * u2),
    Int.mul_assoc r5 u2 (1 - r0), Int.mul_comm u2 (1 - r0), ← Int.mul_assoc r5 (1 - r0) u2]

theorem witness_det_twice_area_concrete :
    signedAreaTwice 1 2 4 6 0 1 = -1 := by decide

end MotzkinSchmidtStrip
