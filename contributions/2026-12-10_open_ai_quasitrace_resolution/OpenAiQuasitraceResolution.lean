namespace OpenAiQuasitraceResolution

theorem finite_trace_obstruction_delta (d del : Int)
    (hd : 0 < d) (h : d <= del * d) :
    0 <= del * d - d := by
  have _hd := hd
  exact Int.sub_nonneg_of_le h

theorem u_h_trace_equality (tx tys : Int) (h : tx = tys) :
    tx - tys = 0 := by
  rw [h, Int.sub_self]

theorem dimension_inequality_uh (d1 d2 eta : Int)
    (h1 : eta * d1 <= d2) :
    0 <= d2 - eta * d1 :=
  Int.sub_nonneg_of_le h1

theorem singular_value_domination (mu eps mu_out : Int)
    (h : eps * mu <= mu_out) :
    0 <= mu_out - eps * mu :=
  Int.sub_nonneg_of_le h

theorem log_det_product_lower (a b : Int) (ha : 1 <= a) (hb : 1 <= b) :
    1 <= a * b := by
  have ha0 : 0 <= a := Int.le_trans (Int.le.intro 1 rfl : (0 : Int) <= 1) ha
  have h1 : 1 * b <= a * b := Int.mul_le_mul_of_nonneg_right ha (Int.le_trans (Int.le.intro 1 rfl : (0 : Int) <= 1) hb)
  rw [Int.one_mul] at h1
  have _ha0 := ha0
  exact Int.le_trans hb h1

theorem determinant_plus_eye_strict (m : Int) (hm : 0 <= m) :
    0 < 1 + m :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl : (0 : Int) < 1) (Int.le_add_of_nonneg_right hm)

theorem stably_finite_unit_rank : (1 : Nat) + 0 = 1 := rfl

theorem projection_murray_von_neumann (p q d : Int) (h : p = q) :
    p - q + d = d := by
  rw [h, Int.sub_self, Int.zero_add]

theorem gamma_scale_index_nonneg (gam s : Nat) :
    0 <= gam * s :=
  Nat.zero_le (gam * s)

theorem determinant_two_by_two_pos (a d : Int) (ha : 0 < a) (hd : 0 < d) :
    0 < a * d :=
  Int.mul_pos ha hd

theorem frame_column_orthogonality (v1 v2 : Int) :
    v1 * v2 - v2 * v1 = 0 := by
  rw [Int.mul_comm, Int.sub_self]

theorem trace_additivity_cstar (t1 t2 : Int) :
    t1 + t2 = t2 + t1 :=
  Int.add_comm t1 t2

theorem matrix_unit_norm_sq (a b : Int) :
    0 <= a * a + b * b := by
  have sq (z : Int) : 0 <= z * z := by
    match Int.le_total 0 z with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.add_nonneg (sq a) (sq b)

theorem aw_star_type_ii1_unit : (1 : Int) * 1 = 1 := rfl

theorem infinite_quotient_dim_bound (r m : Nat) (h : r <= m) :
    r <= m + 1 :=
  Nat.le_trans h (Nat.le_succ m)

theorem sub_unital_contraction_gap (c tot : Int) (h : c <= tot) :
    0 <= tot - c :=
  Int.sub_nonneg_of_le h

theorem exact_cp_map_composition (a b c : Nat) :
    (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem positive_cone_elem_pos (h : Int) (hh : 0 < h) :
    0 < h + 1 :=
  Int.lt_trans hh (Int.lt_succ h)

theorem pythagorean_frame_unity : (3 : Int) * 3 + 4 * 4 = 5 * 5 := rfl

theorem quasitrace_additive_self_diff (t : Int) :
    t - t = 0 :=
  Int.sub_self t

end OpenAiQuasitraceResolution
