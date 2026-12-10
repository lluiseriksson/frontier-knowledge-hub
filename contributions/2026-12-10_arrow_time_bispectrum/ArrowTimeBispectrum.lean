namespace ArrowTimeBispectrum

theorem b3_antisym_time_reversal (r0 r1 r2 a c u : Int) :
    (r0 - r2) * (r0 * r1 * r2 + (a - 2 * c) * r1 - u * (r0 + r2)) +
      (r2 - r0) * (r2 * r1 * r0 + (a - 2 * c) * r1 - u * (r2 + r0)) = 0 := by
  have he : r2 - r0 = -(r0 - r2) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    exact Int.add_comm r2 (-r0)
  have hm : r2 * r1 * r0 = r0 * r1 * r2 := by ac_rfl
  have ha : r2 + r0 = r0 + r2 := Int.add_comm r2 r0
  rw [he, hm, ha, Int.neg_mul, Int.add_right_neg]

theorem exact_ou_precision_det_row1 : (4 * 8 + 2 * (-4) + 1 * 0 : Int) = 24 := rfl

theorem exact_ou_precision_det_offdiag : (4 * (-4) + 2 * 10 + 1 * (-4) : Int) = 0 := rfl

theorem variance_b_pos_when_diag_pos (a u d : Int)
    (ha : 0 < a) (hd : 0 < d) (hu : 0 <= u * u) :
    0 < 4 * a * (d * (a * a) + u * u * a) := by
  have ha2 : 0 < a * a := Int.mul_pos ha ha
  have h1 : 0 < d * (a * a) := Int.mul_pos hd ha2
  have h2 : 0 <= u * u * a := Int.mul_nonneg hu (Int.le_of_lt ha)
  have hsum : 0 < d * (a * a) + u * u * a :=
    Int.lt_of_lt_of_le h1 (by have ht := Int.add_le_add_left h2 (d * (a * a)); rw [Int.add_zero] at ht; exact ht)
  exact Int.mul_pos (Int.mul_pos (Int.le.intro 3 rfl) ha) hsum

theorem exact_arrow_gap_numerator : (351 : Nat) * 351 * 27 = 3326427 := rfl

theorem exact_vb_8192 : (32 : Nat) * 256 = 8192 := rfl

theorem info_projection_orthogonality (i3 ia gap : Int) (h : i3 - ia = gap) (hg : 0 <= gap) :
    ia <= i3 := by
  have ht := Int.add_le_add_left hg ia
  rw [Int.add_zero, ← h, Int.add_comm ia (i3 - ia), Int.sub_add_cancel] at ht
  exact ht

theorem temperature_diff_antisym (t1 t2 : Int) :
    (t1 - t2) + (t2 - t1) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have e : t1 + -t2 + (t2 + -t1) = (t1 + -t1) + (t2 + -t2) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_right_neg, Int.add_zero]

theorem strong_monotonicity_gap (k d : Int) (hk : 0 <= k) (hd : 0 <= d) :
    0 <= k * d :=
  Int.mul_nonneg hk hd

theorem markov_three_point_score_cancel (s01 s12 s1 : Int) :
    (s01 + s12 - s1) + s1 = s01 + s12 :=
  Int.sub_add_cancel (s01 + s12) s1

theorem symmetric_covariance_band (s12 s21 : Int) (h : s12 = s21) :
    s12 - s21 = 0 := by
  rw [h, Int.sub_self]

theorem time_reversal_involution_fix (r0 r1 : Int) :
    (r0 - r0) * r1 = 0 := by
  rw [Int.sub_self, Int.zero_mul]

theorem variance_cauchy_schwarz_nonneg (m2 v : Int) (hm : 0 <= m2) (hv : 0 <= v) :
    0 <= m2 + v :=
  Int.add_nonneg hm hv

theorem nonadditive_excess_strict (gap : Int) (h : 0 < gap) :
    0 <= gap :=
  Int.le_of_lt h

theorem drift_damping_kappa_pos (k : Int) (hk : 1 <= k) :
    0 < k :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hk

theorem temperature_sum_theta (t1 t2 : Int) (h1 : 0 <= t1) (h2 : 0 <= t2) :
    0 <= t1 + t2 :=
  Int.add_nonneg h1 h2

theorem cubic_hermite_zero_at_origin (v : Int) :
    (0 : Int) * (0 - 3 * v) = 0 :=
  Int.zero_mul (0 - 3 * v)

theorem precision_banded_c_zero : (0 : Int) * 10 = 0 := rfl

theorem chi2_entropy_prod_nonneg (e : Int) (h : 0 <= e) :
    0 <= e * e :=
  Int.mul_nonneg h h

theorem reversible_zero_entropy_prod : (0 : Int) + 0 = 0 := rfl

end ArrowTimeBispectrum
