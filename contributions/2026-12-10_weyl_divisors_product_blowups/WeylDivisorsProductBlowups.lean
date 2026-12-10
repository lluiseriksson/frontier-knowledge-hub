namespace WeylDivisorsProductBlowups

theorem cremona_difference_invariant (d m k : Int) :
    (d - k) - (m - k) = d - m := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have hk : -k + k = 0 := by rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  have heq : (d + -k) + (-m + k) = (d + -m) + (-k + k) := by ac_rfl
  rw [heq, hk, Int.add_zero]

theorem cremona_self_sum_preservation (d m1 m2 k : Int) :
    (d - k) + (m1 - k) + (m2 - k) = d + m1 + m2 - 3 * k := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have h3 : -(3 * k) = -k + -k + -k := by
    have h3m : 3 * k = k + k + k := by
      have hm : (3 : Int) = 2 + 1 := rfl
      rw [hm, Int.add_mul, Int.two_mul, Int.one_mul]
    rw [h3m, Int.neg_add, Int.neg_add]
  rw [h3]
  ac_rfl

theorem anticanonical_coeff_p2xp2 :
    ((2 : Int) - 1) * (3 - 1) - 1 = 1 := rfl

theorem anticanonical_coeff_p3xp3 :
    ((3 : Int) - 1) * (3 - 1) - 1 = 3 := rfl

theorem product_two_noether_expand (d1 d2 : Int) :
    (d1 + d2) * (d1 + d2) = d1 * d1 + d2 * d2 + 2 * (d1 * d2) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm d2 d1, Int.two_mul]
  ac_rfl

theorem max_noether_bound_slack (lhs c e : Int) (h : lhs = c + e) :
    lhs - c = e := by
  rw [h, Int.add_comm c e, Int.add_sub_cancel]

theorem multidegree_sum_monotone (d1 d2 : Int) (hd1 : 0 <= d1) (hd2 : 0 <= d2) :
    0 <= d1 + d2 :=
  Int.add_nonneg hd1 hd2

theorem blowup_point_coeff_bound (d m : Int) (h : m <= d) :
    0 <= d - m :=
  Int.sub_nonneg_of_le h

theorem divisor_intersection_bilin (a d e m : Int)
    (hm : e * m <= a * d) :
    0 <= a * d - e * m :=
  Int.sub_nonneg_of_le hm

theorem picard_rank_product_blowup (p s : Nat) (hp : 1 <= p) :
    s <= (p - 1) + s :=
  Nat.le_add_left s (p - 1) |> fun x => by
    have _hp := hp
    exact x

theorem nef_cone_pullback_nonneg (x y : Int) (hx : 0 <= x) (hy : 0 <= y) :
    0 <= x + y :=
  Int.add_nonneg hx hy

theorem weyl_orbit_strict_degree (d0 d1 : Int) (h : d0 < d1) :
    0 < d1 - d0 :=
  Int.sub_pos_of_lt h

theorem product_ambient_dim (a p : Nat) :
    0 <= a * p :=
  Nat.zero_le (a * p)

theorem divisor_strictly_decreasing (d0 d1 : Nat) (h : d0 < d1) :
    d0 + 1 <= d1 :=
  h

theorem exceptional_divisors_sq_sum (m1 m2 : Int) :
    0 <= m1 * m1 + m2 * m2 := by
  have h1 : 0 <= m1 * m1 := by
    match Int.le_total 0 m1 with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  have h2 : 0 <= m2 * m2 := by
    match Int.le_total 0 m2 with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.add_nonneg h1 h2

theorem linear_relation_c_plus_two (ad sum_m c : Int) (h : ad - sum_m = c + 2) :
    ad - sum_m - 2 = c := by
  rw [h, Int.add_sub_cancel]

theorem self_intersection_even (d1 d2 : Int) :
    0 <= 2 * (d1 * d2) -> 2 * (d1 * d2) = d1 * d2 + d1 * d2 := by
  intro _h
  exact Int.two_mul (d1 * d2)

theorem factor_count_pos (p : Nat) (hp : 2 <= p) :
    0 < p - 1 := by
  have h1 : 1 <= p - 1 := by
    have hps : p = (p - 2) + 2 := (Nat.sub_add_cancel hp).symm
    rw [hps]
    exact Nat.succ_le_succ (Nat.zero_le (p - 2))
  exact h1

theorem effective_class_shift (d1 d2 d : Int) (h : d1 <= d2) :
    d1 + d <= d2 + d :=
  Int.add_le_add_right h d

theorem canonical_zero_diff (k : Int) :
    k - k = 0 :=
  Int.sub_self k

end WeylDivisorsProductBlowups
