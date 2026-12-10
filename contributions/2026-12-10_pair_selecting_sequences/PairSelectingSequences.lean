namespace PairSelectingSequences

theorem involution_half_pair_orbits (k f : Int) :
    (k * k - f * f) = (k - f) * (k + f) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
  simp only [Int.neg_mul]
  have e1 : f * k = k * f := Int.mul_comm f k
  rw [e1]
  have e : k * k + -(k * f) + (k * f + -(f * f)) =
      (k * k + -(f * f)) + (k * f + -(k * f)) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero]

theorem odd_half_k_even (m : Nat) :
    (2 * (2 * m + 1)) % 2 = 0 := by
  rw [Nat.mul_comm]
  exact Nat.mul_mod_left (2 * m + 1) 2

theorem k_six_bound_seventeen : (6 : Nat) * 6 / 2 - 1 = 17 := rfl

theorem k_two_bound_one : (2 : Nat) * 2 / 2 - 1 = 1 := rfl

theorem pss_bound_below_half_sq (m k2 : Int) (h : m <= k2 - 1) :
    m + 1 <= k2 := by
  have ht := Int.add_le_add_right h 1
  rw [Int.sub_add_cancel] at ht
  exact ht

theorem remaining_swaps_even (k f : Nat) (h : f <= k) :
    k - f + f = k :=
  Nat.sub_add_cancel h

theorem fixed_point_diag_nonneg (f : Int) :
    0 <= f * f := by
  match Int.le_total 0 f with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -f := by
      have ht := Int.add_le_add_right h (-f)
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-f) * (-f) = f * f := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem involution_order_two_step (x : Int) :
    -(-x) = x :=
  Int.neg_neg x

theorem span_at_least_two (n : Nat) (hn : 2 <= n) :
    1 < n :=
  Nat.lt_of_lt_of_le (Nat.lt_succ_self 1) hn

theorem orbit_partition_sum (f2 o2 tot : Int) (h : f2 + 2 * o2 = tot) :
    tot - f2 = 2 * o2 := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem period_pos_nonempty (m : Int) (hm : 1 <= m) :
    0 < m :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hm

theorem alphabet_size_ge_two (k : Int) (hk : 2 <= k) :
    0 < k :=
  Int.lt_of_lt_of_le (Int.le.intro 1 rfl) hk

theorem tuple_space_square_pos (k : Int) (hk : 1 <= k) :
    0 < k * k :=
  Int.mul_pos (Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hk)
    (Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hk)

theorem reduce_f_difference (m1 m2 : Int) (h : m1 <= m2) :
    0 <= m2 - m1 :=
  Int.sub_nonneg_of_le h

theorem two_element_orbit_size_two (o : Nat) :
    (2 * o) % 2 = 0 := by
  rw [Nat.mul_comm]
  exact Nat.mul_mod_left o 2

theorem fixed_point_self_map (a b : Int) (h : a = b) :
    a - b = 0 := by
  rw [h, Int.sub_self]

theorem unordered_pair_symm (a b : Nat) :
    a + b = b + a :=
  Nat.add_comm a b

theorem mod_shift_involution_six : (0 + 3 + 3 : Nat) % 6 = 0 := rfl

theorem k10_bound_forty_nine : (10 : Nat) * 10 / 2 - 1 = 49 := rfl

theorem zero_fixed_points_full_pairs : (0 : Int) * 0 = 0 := rfl

end PairSelectingSequences
