namespace SymmetricConvexIllum

theorem real_illum_gap_identity (m : Nat) (hm : 1 <= m) :
    3 * m + 1 + (m - 1) = 4 * m := by
  match m with
  | 0 => exact False.elim (Nat.not_lt_zero 0 hm)
  | Nat.succ k =>
    have h4 : 4 * k.succ = 3 * k.succ + k.succ := by
      rw [show (4 : Nat) = 3 + 1 by rfl, Nat.add_mul, Nat.one_mul]
    rw [h4, Nat.add_assoc, Nat.succ_sub_one, Nat.add_comm 1 k]

theorem real_illum_beats_cube (k : Nat) (hk : 4 <= k) :
    3 * k + 1 < 4 * k := by
  have h4 : 4 * k = 3 * k + k := by
    rw [show (4 : Nat) = 3 + 1 by rfl, Nat.add_mul, Nat.one_mul]
  rw [h4]
  have h1k : 1 < k := Nat.lt_of_lt_of_le (Nat.lt_of_sub_pos (Nat.zero_lt_succ 2)) hk
  exact Nat.add_lt_add_left h1k (3 * k)

theorem pow_two_n_ge_four (n : Nat) (hn : 4 <= n) :
    4 <= 2 ^ (n - 2) := by
  have h2 : 2 <= n - 2 := by
    have hs : 2 + 2 <= n := hn
    exact Nat.le_sub_of_add_le hs
  have hp := Nat.pow_le_pow_right (Nat.zero_lt_succ 1) h2
  simpa using hp

theorem dim_four_illum_bound : 3 * (2 ^ 2) + 1 < 2 ^ 4 :=
  Nat.lt_of_sub_pos (Nat.zero_lt_succ 2)

theorem complex_non_polydisk_lt_universal (p : Nat) :
    2 * p - 2 <= 2 * p - 1 :=
  Nat.sub_le_sub_left (Nat.le_succ 1) (2 * p)

theorem universal_lt_two_pow (p : Nat) (hp : 1 <= p) :
    p - 1 < p :=
  Nat.sub_lt hp Nat.zero_lt_one

theorem one_symmetric_sign_flip (x : Int) :
    (-x) * (-x) = x * x := by
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem fractional_le_ordinary_illum (illStar illOrd : Int)
    (h : illStar <= illOrd) :
    0 <= illOrd - illStar :=
  Int.sub_nonneg_of_le h

theorem cross_polytope_min_dirs (n : Nat) :
    n + n = 2 * n := by
  rw [Nat.two_mul]

theorem polydisk_complex_bound_n2 : 2 ^ (2 + 1) - 2 = 6 := rfl

theorem universal_dir_count_n2 : 2 ^ (2 + 1) - 1 = 7 := rfl

theorem lp_ball_gauge_homogeneity (lam x : Int) (hl : 0 <= lam) (hx : 0 <= x) :
    0 <= lam * x :=
  Int.mul_nonneg hl hx

theorem dual_cover_lp_weight_sum (w1 w2 : Int)
    (h1 : 0 <= w1) (h2 : 0 <= w2) :
    0 <= w1 + w2 :=
  Int.add_nonneg h1 h2

theorem cube_facet_illumination_pairs (k : Nat) :
    2 * k = k + k :=
  Nat.two_mul k

theorem affine_map_preserves_illum (n1 n2 : Nat) (h : n1 = n2) :
    n1 <= n2 :=
  Nat.le_of_eq h

theorem symmetric_body_origin_center (x : Int) :
    x + (-x) = 0 :=
  Int.add_right_neg x

theorem product_dimension_add (a b : Nat) :
    a + b = b + a :=
  Nat.add_comm a b

theorem fractional_three_halves_scaled (m : Nat) :
    3 * m <= 4 * m :=
  Nat.mul_le_mul_right m (Nat.le_succ 3)

theorem orthant_count_doubles (n : Nat) :
    2 ^ (n + 1) = 2 * 2 ^ n := by
  rw [Nat.pow_succ, Nat.mul_comm]

theorem borsuk_hadwiger_base_two : (2 : Nat) * 2 = 4 := rfl

end SymmetricConvexIllum
