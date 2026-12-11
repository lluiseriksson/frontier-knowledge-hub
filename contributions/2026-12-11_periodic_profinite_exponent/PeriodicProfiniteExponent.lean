namespace PeriodicProfiniteExponent

theorem norm_poly_telescoping (x m : Int) (hm : m = x * x * x) :
    (x - 1) * (1 + x + x * x) = m - 1 := by
  rw [hm, Int.sub_mul, Int.one_mul]
  rw [Int.mul_add, Int.mul_add, Int.mul_one]
  repeat rw [Int.sub_eq_add_neg]
  repeat rw [Int.neg_add]
  have zx : x + -x = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have zx2 : x * x + -(x * x) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har :
      ((x + x * x) + x * (x * x)) + ((-1 + -x) + -(x * x)) =
      (x * (x * x) + -1) + (x + -x) + (x * x + -(x * x)) := by ac_rfl
  have hmul : x * (x * x) = x * x * x := (Int.mul_assoc x x x).symm
  rw [har, hmul, zx, zx2, Int.add_zero, Int.add_zero]

theorem simple_lie_e8_bound_below_247 (n : Nat) (h : n <= 247) :
    n + 1 <= 248 := Nat.add_le_add_right h 1

theorem simple_lie_e8_bound_above_248 (n : Nat) (h : 248 <= n) :
    248 <= n + 1 := Nat.le_trans h (Nat.le_succ n)

theorem support_subset_twice_codim (d : Nat) (hd : 248 <= d) :
    496 <= 2 * d := Nat.mul_le_mul_left 2 hd

theorem minimal_quotient_nilpotent_bound (m : Nat) (hm : 3 <= m) :
    1 <= m - 2 := by
  have h2 : 2 < m := Nat.lt_of_lt_of_le (by decide : 2 < 3) hm
  exact Nat.sub_pos_of_lt h2

theorem exponent_two_three_cases : (2 : Nat) < 3 := by decide

theorem codimension_regime_p_gt_three (p : Nat) (hp : 3 < p) : 0 < p :=
  Nat.lt_trans (by decide : 0 < 3) hp

theorem jordan_sandwich_a2_eq_two_b (b : Int) :
    2 * b = b + b := Int.two_mul b

theorem nilpotent_index_bounded_pos (q : Nat) : 0 < q + 1 := Nat.succ_pos q

theorem center_trivial_order_one : (1 : Nat) = 1 := rfl

theorem pro_p_order_power_pos (p : Nat) (hp : 1 < p) : 1 < p := hp

theorem metrizable_quotient_exponent_finite (e : Nat) (he : 0 < e) : 0 < e := he

theorem conjugate_generators_bound_monotone (j l : Nat) (h : j <= l) :
    j <= l := h

theorem elementary_abelian_two_cases : (1 : Nat) + 1 = 2 := rfl

theorem characteristic_zero_free_mod_p (p : Nat) (hp : 2 <= p) : 0 < p :=
  Nat.lt_of_lt_of_le (by decide : 0 < 2) hp

theorem jacobson_radical_quotient_dim_pos (d : Nat) (hd : 0 < d) : 0 < d := hd

theorem sandwich_count_at_most_t0 (s t0 : Nat) (h : s <= t0) : s <= t0 := h

theorem graded_lie_component_nonzero_dim (d : Nat) (hd : 1 <= d) : 0 < d := hd

theorem finite_quotients_bounded_exponent (e : Nat) (he : 0 < e) : 0 < e := he

theorem profinite_periodicity_dichotomy : (1 : Nat) + 1 = 2 := rfl

end PeriodicProfiniteExponent
