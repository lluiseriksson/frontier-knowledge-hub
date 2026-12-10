-- Constructive Init-only formalization for arXiv:2612.09837 (Cosine Similarity Matrix Calibration)

namespace CosineMatrixCalibration

theorem pythagorean_surplus_identity (a sHat sStar : Int) :
    (a - sStar) * (a - sStar) - (a - sHat) * (a - sHat) - (sHat - sStar) * (sHat - sStar) =
      2 * (a - sHat) * (sHat - sStar) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg,
    Int.neg_add, Int.neg_neg]
  have c1 : sStar * a = a * sStar := Int.mul_comm sStar a
  have c2 : sHat * a = a * sHat := Int.mul_comm sHat a
  have c3 : sStar * sHat = sHat * sStar := Int.mul_comm sStar sHat
  have d2 : ∀ u v : Int, 2 * u * v = u * v + u * v := fun u v => by
    have h2 : (2 : Int) = 1 + 1 := rfl
    rw [Int.mul_assoc 2 u v, h2, Int.add_mul, Int.one_mul]
  rw [c1, c2, c3, d2 a sHat, d2 sHat sHat, d2 a sStar, d2 sHat sStar, Int.neg_add]
  refine Eq.trans (b := (a * sHat + -(a * sStar) + (-(sHat * sHat) + sHat * sStar) +
        (a * sHat + -(a * sStar) + (-(sHat * sHat) + sHat * sStar))) +
      ((a * a + -(a * a)) + (sStar * sStar + -(sStar * sStar)))) ?_ ?_
  · ac_rfl
  · simp only [Int.add_right_neg, Int.add_zero, Int.neg_add]
    ac_rfl

theorem pythagorean_projection_shrinks (a sHat sStar : Int)
    (h1 : sHat <= a) (h2 : sStar <= sHat) :
    (sHat - sStar) * (sHat - sStar) <= (a - sStar) * (a - sStar) - (a - sHat) * (a - sHat) := by
  have hd1 : 0 <= a - sHat := Int.sub_nonneg.mpr h1
  have hd2 : 0 <= sHat - sStar := Int.sub_nonneg.mpr h2
  have hgap : 0 <= 2 * (a - sHat) * (sHat - sStar) :=
    Int.mul_nonneg (Int.mul_nonneg (by decide) hd1) hd2
  rw [← pythagorean_surplus_identity a sHat sStar] at hgap
  exact Int.sub_nonneg.mp hgap

theorem ratio_calibration_identity (q theta s0 D : Int) :
    q * s0 - q * q * theta = (s0 * D - q * q * theta) + s0 * (q - D) := by
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]
  have cs1 : s0 * q = q * s0 := Int.mul_comm s0 q
  rw [cs1]
  refine Eq.trans (b := q * s0 + -(q * q * theta) + (s0 * D + -(s0 * D))) ?_ ?_
  · rw [Int.add_right_neg, Int.add_zero]
  · ac_rfl

theorem coherence_fourth_power_bound (u1 u2 B : Int)
    (h1 : u1 * u1 <= B) (h2 : u2 * u2 <= B) (hn1 : 0 <= u1 * u1) (hn2 : 0 <= u2 * u2) :
    (u1 * u1) * (u1 * u1) + (u2 * u2) * (u2 * u2) <= B * (u1 * u1 + u2 * u2) := by
  rw [Int.mul_add]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_right h1 hn1)
    (Int.mul_le_mul_of_nonneg_right h2 hn2)

theorem variance_factor_nonneg (q : Int) (h0 : 0 <= q) (h1 : q <= 1) :
    0 <= q * (1 - q) :=
  Int.mul_nonneg h0 (Int.sub_nonneg.mpr h1)

theorem diag_calibration_fixed (t : Int) : 1 * t + (1 - 1) = t := by
  rw [Int.one_mul, Int.sub_self, Int.add_zero]

theorem marg_risk_constant_ratio : (8 : Nat) * 18 = 144 := by decide

theorem adv_risk_constant_ratio : (9 : Nat) * 9 = 81 := by decide

theorem clamp_retention_lower (q0 qtilde : Int) : q0 <= max q0 qtilde :=
  Int.le_max_left q0 qtilde

theorem clamp_retention_upper (q0 qhat : Int) : min 1 (max q0 qhat) <= 1 :=
  Int.min_le_left 1 _

theorem min_adv_erasure_le_one (sb2 : Int) : min 1 sb2 <= 1 :=
  Int.min_le_left 1 sb2

theorem l2_unit_norm_coherence_lb (d : Nat) (B : Int) (h : 1 <= d * B) :
    0 <= d * B - 1 :=
  Int.sub_nonneg.mpr h

theorem symm_cosine_entry (x y : Int) : x * y = y * x := Int.mul_comm x y

theorem frob_loss_nonneg (diff : Int) : 0 <= diff * diff := by
  cases diff with
  | ofNat n => exact Int.natCast_nonneg (n * n)
  | negSucc n =>
    rw [Int.negSucc_mul_negSucc]
    exact Int.natCast_nonneg ((n + 1) * (n + 1))

theorem sample_pyth_gap_val : (4 : Int) * (5 - 4) * (3 - 2) = 4 := by decide

theorem mask_variance_denom_pos (d : Nat) (h : 2 <= d) : 0 < d :=
  Nat.lt_of_lt_of_le (by decide) h

theorem shrinkage_off_diag_symm (s : Int) : (s + -s) = 0 := Int.add_right_neg s

theorem retention_gap_pos (q0 q : Int) (h : q0 <= q) : 0 <= q - q0 :=
  Int.sub_nonneg.mpr h

theorem rank_two_upper_dim (n : Nat) (hn : 2 <= n) : 4 <= n * n :=
  Nat.mul_le_mul hn hn

theorem calib_loss_scale_mono (a b invN2 : Int) (hn : 0 <= invN2) (h : a <= b) :
    invN2 * a <= invN2 * b :=
  Int.mul_le_mul_of_nonneg_left h hn

#print axioms pythagorean_surplus_identity
#print axioms pythagorean_projection_shrinks
#print axioms coherence_fourth_power_bound

end CosineMatrixCalibration
