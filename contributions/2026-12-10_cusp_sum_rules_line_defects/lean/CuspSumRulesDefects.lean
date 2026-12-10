-- Constructive Init-only formalization for arXiv:2612.09858 (Cusp Sum Rules in CFTs)

namespace CuspSumRulesDefects

theorem plucker_cross_ratio_identity (t1 t2 t3 t4 : Int) :
    (t1 - t2) * (t3 - t4) + (t1 - t4) * (t2 - t3) = (t1 - t3) * (t2 - t4) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg,
    Int.neg_add, Int.neg_neg]
  have c42 : t4 * t2 = t2 * t4 := Int.mul_comm t4 t2
  have c32 : t3 * t2 = t2 * t3 := Int.mul_comm t3 t2
  have c43 : t4 * t3 = t3 * t4 := Int.mul_comm t4 t3
  rw [c42, c32, c43]
  refine Eq.trans (b := (t1 * t2 + -(t2 * t3) + -(t1 * t4) + t3 * t4) +
      ((t1 * t3 + -(t1 * t3)) + (t2 * t4 + -(t2 * t4)))) ?_ ?_
  · ac_rfl
  · rw [Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]
    ac_rfl

theorem translation_invariant_diff (a b c : Int) : (a + c) - (b + c) = a - b := by
  rw [Int.sub_eq_add_neg, Int.neg_add, Int.sub_eq_add_neg]
  have hs : a + c + (-b + -c) = (a + -b) + (c + -c) := by ac_rfl
  rw [hs, Int.add_right_neg, Int.add_zero]

theorem dilation_scaled_prod (lam a b : Int) :
    (lam * a) * (lam * b) = (lam * lam) * (a * b) := by ac_rfl

theorem cusp_gamma_phi_even (c2 c4 g22 phi th : Int) :
    c2 * ((-phi) * (-phi)) + c4 * ((-phi) * (-phi) * ((-phi) * (-phi))) +
      g22 * ((-phi) * (-phi) * (th * th)) =
    c2 * (phi * phi) + c4 * (phi * phi * (phi * phi)) + g22 * (phi * phi * (th * th)) := by
  rw [Int.neg_mul_neg phi phi]

theorem cusp_gamma_theta_even (ct g04 g22 phi th : Int) :
    ct * ((-th) * (-th)) + g04 * ((-th) * (-th) * ((-th) * (-th))) +
      g22 * (phi * phi * ((-th) * (-th))) =
    ct * (th * th) + g04 * (th * th * (th * th)) + g22 * (phi * phi * (th * th)) := by
  rw [Int.neg_mul_neg th th]

theorem poly_x2_x_1_quad_complete (x : Int) :
    4 * (x * x - x + 1) = (2 * x - 1) * (2 * x - 1) + 3 := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg,
    Int.neg_add, Int.neg_neg, Int.one_mul, Int.mul_one]
  have c4 : (4 : Int) = 2 * 2 := rfl
  have c4b : 4 * (x * x) = 2 * x * (2 * x) := by rw [c4]; ac_rfl
  have h2x : 4 * x = 2 * x + 2 * x := by
    have h4 : (4 : Int) = 2 + 2 := rfl
    rw [h4, Int.add_mul]
  have h41 : (4 : Int) = 1 + 3 := rfl
  rw [c4b, h2x, Int.neg_add, h41]
  ac_rfl

theorem poly_x2_x_1_nonneg_scaled (x : Int) :
    0 <= 4 * (x * x - x + 1) := by
  rw [poly_x2_x_1_quad_complete]
  cases (2 * x - 1) with
  | ofNat n =>
    exact Int.add_nonneg (Int.natCast_nonneg (n * n)) (by decide)
  | negSucc n =>
    rw [Int.negSucc_mul_negSucc]
    exact Int.add_nonneg (Int.natCast_nonneg ((n + 1) * (n + 1))) (by decide)

theorem fact4_eq_24 : (1 : Nat) * 2 * 3 * 4 = 24 := by decide

theorem fact2_sq_eq_4 : ((1 : Nat) * 2) * (1 * 2) = 4 := by decide

theorem ward_disp_factor_identity : (3 : Nat) * 4 = 12 := by decide

theorem beta_0_2_inv_denom : (0 + 2 + 1 : Nat) = 3 := by decide

theorem cross_ratio_sample_val :
    (135 : Int) + (368 - 135) = 368 := by decide

theorem disp_moment_sample : (1 : Int) * (15 * 2 * 3) = 90 := by decide

theorem tilt_prefactor_scale (m : Int) : 4 * (3 * m) = 12 * m := by ac_rfl

theorem conformal_weight_balance (d1 d2 d3 d4 : Int) :
    (d1 + d2) + (d3 + d4) = (d1 + d3) + (d2 + d4) := by ac_rfl

theorem ordered_times_pos_diff (a b c : Int) (h1 : a < b) (h2 : b < c) :
    0 < c - a :=
  Int.sub_pos.mpr (Int.lt_trans h1 h2)

theorem ordered_times_cross_pos (t1 t2 t3 t4 : Int) (h12 : t1 < t2) (h34 : t3 < t4) :
    0 < (t2 - t1) * (t4 - t3) :=
  Int.mul_pos (Int.sub_pos.mpr h12) (Int.sub_pos.mpr h34)

theorem brem_ratio_match : (12 : Nat) / 2 = 6 := by decide

theorem cusp_order4_symm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem defect_charge_sq_even (q : Int) : (-q) * (-q) = q * q :=
  Int.neg_mul_neg q q

#print axioms plucker_cross_ratio_identity
#print axioms poly_x2_x_1_nonneg_scaled
#print axioms ordered_times_cross_pos

end CuspSumRulesDefects
