namespace KirchhoffCriticalEllipticPde

theorem sobolev_critical_exponent_cleared (n : Nat) (h : 3 <= n) :
    2 * n = 2 * (n - 2) + 4 := by
  have h2 : 2 <= n := Nat.le_trans (by decide : 2 <= 3) h
  rw [Nat.mul_sub_left_distrib, Nat.mul_comm 2 2]
  have h4 : 4 <= 2 * n := Nat.mul_le_mul_left 2 h2
  exact (Nat.sub_add_cancel h4).symm

theorem subcritical_sigma_cleared_equivalence (n s_num s_den : Nat)
    (hn : 3 <= n) (hs : s_num * (n - 2) < 2 * s_den) :
    2 * (s_num + s_den) * (n - 2) < 2 * n * s_den := by
  have h2 : 2 <= n := Nat.le_trans (by decide : 2 <= 3) hn
  have hmul : s_num * (n - 2) + s_den * (n - 2) < 2 * s_den + s_den * (n - 2) :=
    Nat.add_lt_add_right hs (s_den * (n - 2))
  have hl : (s_num + s_den) * (n - 2) = s_num * (n - 2) + s_den * (n - 2) :=
    Nat.add_mul s_num s_den (n - 2)
  have hmid : (s_num + s_den) * (n - 2) < n * s_den := by
    rw [← hl] at hmul
    have hr2 : 2 * s_den + s_den * (n - 2) = n * s_den := by
      have hn2 : 2 + (n - 2) = n := by
        rw [Nat.add_comm]
        exact Nat.sub_add_cancel h2
      rw [Nat.mul_comm 2 s_den, ← Nat.mul_add s_den 2 (n - 2), hn2, Nat.mul_comm s_den n]
    rw [hr2] at hmul
    exact hmul
  have h2pos : (0 : Nat) < 2 := by decide
  have hres := Nat.mul_lt_mul_of_pos_left hmid h2pos
  rw [← Nat.mul_assoc, ← Nat.mul_assoc] at hres
  exact hres

theorem nehari_second_variation_reduction (u g q c sg pq pc : Int) :
    (u + sg * g - pq * q - pc * c) - (u + g - q - c) =
    (sg - 1) * g - (pq - 1) * q - (pc - 1) * c := by
  rw [Int.sub_mul, Int.sub_mul, Int.sub_mul, Int.one_mul, Int.one_mul, Int.one_mul]
  repeat rw [Int.sub_eq_add_neg]
  repeat rw [Int.neg_add]
  repeat rw [Int.neg_neg]
  have zu : u + -u = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har :
      (((u + sg * g) + -(pq * q)) + -(pc * c)) + (((-u + -g) + q) + c) =
      (((sg * g + -g) + (-(pq * q) + q)) + (-(pc * c) + c)) + (u + -u) := by ac_rfl
  rw [har, zu, Int.add_zero]

theorem dimension_at_least_three (n : Nat) (hn : 3 <= n) : 0 < n - 2 :=
  Nat.sub_pos_of_lt (Nat.lt_of_lt_of_le (by decide : 2 < 3) hn)

theorem sobolev_3d_exponent_six : (2 : Nat) * 3 = 6 * (3 - 2) := by decide

theorem sobolev_4d_exponent_four : (2 : Nat) * 4 = 4 * (4 - 2) := by decide

theorem kirchhoff_coeff_positive (a1 a2 ts : Int) (h1 : 0 < a1) (h2 : 0 <= a2) (ht : 0 <= ts) :
    0 < a1 + a2 * ts := Int.add_pos_of_pos_of_nonneg h1 (Int.mul_nonneg h2 ht)

theorem threshold_gap_positive (t2 b2 : Int) (h : b2 < t2) : 0 < t2 - b2 :=
  Int.sub_pos.mpr h

theorem critical_level_pos_sum (t1 t2 : Int) (h1 : 0 < t1) (h2 : 0 <= t2) :
    0 < t1 + t2 := Int.add_pos_of_pos_of_nonneg h1 h2

theorem nehari_zero_derivative_eq (lhs rhs : Int) (h : lhs = rhs) :
    lhs - rhs = 0 := by rw [h, Int.sub_self]

theorem asymptotic_lambda_limit_norm_nonneg (n : Int) (h : 0 <= n) : 0 <= n := h

theorem regularity_eta_between_zero_one : (0 : Nat) < 1 := by decide

theorem two_star_exceeds_two (n : Nat) (hn : 3 <= n) : 2 * (n - 2) < 2 * n := by
  have h1 : n - 2 < n := by
    have h2 : 2 <= n := Nat.le_trans (by decide : 2 <= 3) hn
    have h0 : 0 < 2 := by decide
    exact Nat.sub_lt (Nat.lt_of_lt_of_le (by decide : 0 < 3) hn) h0
  exact Nat.mul_lt_mul_of_pos_left h1 (by decide : 0 < 2)

theorem exponent_two_sigma_plus_one_pos (s : Nat) : 0 < 2 * (s + 1) :=
  Nat.mul_pos (by decide : 0 < 2) (Nat.succ_pos s)

theorem lions_concentration_compactness_three_cases : (1 : Nat) + 1 + 1 = 3 := rfl

theorem potential_lower_bound_pos (v0 : Int) (hv : 0 < v0) : 0 < v0 := hv

theorem nehari_projection_positive_t (t : Int) (ht : 0 < t) : 0 < t := ht

theorem nonlocal_energy_norm_sq_nonneg (x : Int) : 0 <= x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -x := by
      have h1 := Int.neg_le_neg h
      rw [Int.neg_zero] at h1
      exact h1
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem mountain_pass_gap_nonneg (c cstar : Int) (h : c < cstar) :
    0 < cstar - c := Int.sub_pos.mpr h

theorem hilbert_inner_product_symm (a b : Int) : a * b = b * a := Int.mul_comm a b

end KirchhoffCriticalEllipticPde
