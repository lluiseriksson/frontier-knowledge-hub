namespace FrobOpDnnComplexity

theorem singular_count_lt_four_frob (r n b2 : Int)
    (h1 : r < 4 * n) (h2 : n <= b2) :
    r < 4 * b2 :=
  Int.lt_of_lt_of_le h1 (Int.mul_le_mul_of_nonneg_left h2 (Int.le.intro 4 rfl))

theorem trailing_contraction_three_quarters (h2 w2 : Int)
    (hw : 4 * w2 <= h2) :
    3 * h2 <= 4 * (h2 - w2) := by
  rw [Int.mul_sub]
  have ht := Int.sub_le_sub_left hw (4 * h2)
  rw [show 4 * h2 - h2 = 3 * h2 by
    have e2 : 4 * h2 - 1 * h2 = (4 - 1) * h2 := (Int.sub_mul 4 1 h2).symm
    rw [Int.one_mul, show (4 : Int) - 1 = 3 by rfl] at e2
    exact e2] at ht
  exact ht

theorem frob_cross_layer_term_nonneg (bj bj1 : Int) (h1 : 0 <= bj) (h2 : 0 <= bj1) :
    0 <= (bj * bj) * (bj1 * bj1) :=
  Int.mul_nonneg (Int.mul_nonneg h1 h1) (Int.mul_nonneg h2 h2)

theorem op_norm_unit_contraction (l h : Int) (hl0 : 0 <= l) (hl1 : l <= 1) (hh : 0 <= h) :
    l * h <= h := by
  have _gl := hl0
  have ht := Int.mul_le_mul_of_nonneg_right hl1 hh
  rw [Int.one_mul] at ht
  exact ht

theorem orthogonal_energy_pythagorean (hp hq : Int) (h1 : 0 <= hp) (h2 : 0 <= hq) :
    hq <= hp + hq := by
  have _g := h2
  have ht := Int.add_le_add_right h1 hq
  rw [Int.zero_add] at ht
  exact ht

theorem covering_epsilon_radius_pos (eps b : Int) (he : 0 < eps) (hb : eps <= b) :
    0 < b :=
  Int.lt_of_lt_of_le he hb

theorem one_lipschitz_activation_bound (a b d : Int) (h1 : 0 <= d) (h2 : a - b <= d) :
    0 <= d - (a - b) := by
  have _gd := h1
  exact Int.sub_nonneg_of_le h2

theorem depth_at_least_three (k : Int) (hk : 3 <= k) :
    2 <= k - 1 :=
  Int.sub_le_sub_right hk 1

theorem operator_le_frobenius_sq (op f2 : Int) (h : op * op <= f2) :
    0 <= f2 - op * op :=
  Int.sub_nonneg_of_le h

theorem sample_complexity_quartic_scale (t1 t2 : Int) (h1 : 0 <= t1) (h2 : t1 <= t2) :
    t1 * t1 <= t2 * t2 :=
  Int.mul_le_mul h2 h2 h1 (Int.le_trans h1 h2)

theorem singular_cutoff_half_sq : (1 : Nat) * 1 + 3 = 2 * 2 := rfl

theorem frob_b1_ge_one (b : Int) (hb : 1 <= b) :
    1 <= b * b := by
  have hm := Int.mul_le_mul hb hb (Int.le.intro 1 rfl) (Int.le_trans (Int.le.intro 1 rfl) hb)
  simpa using hm

theorem delta_fail_prob_upper (d : Int) (h : 0 <= d) :
    d <= d + 1 := by
  have _g := h
  have ht := Int.add_le_add_left (Int.le.intro 1 rfl : (0 : Int) <= 1) d
  rw [Int.add_zero] at ht
  exact ht

theorem cross_layer_frob_sum_72 : (36 : Nat) + 36 = 72 := rfl

theorem rademacher_complexity_nonneg (r : Int) (hr : 0 <= r) :
    0 <= r + 0 := by
  rw [Int.add_zero]
  exact hr

theorem linear_degenerate_norm_prod (b1 b2 : Int) (h1 : 0 <= b1) (h2 : 0 <= b2) :
    0 <= b1 * b2 :=
  Int.mul_nonneg h1 h2

theorem parallel_perp_norm_comm (p q : Int) :
    p + q = q + p :=
  Int.add_comm p q

theorem network_width_pos (m : Int) (hm : 1 <= m) :
    0 < m :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hm

theorem half_norm_gap_four : (4 : Nat) - 1 = 3 := rfl

theorem zero_weight_matrix_op : (0 : Int) * 0 = 0 := rfl

end FrobOpDnnComplexity
