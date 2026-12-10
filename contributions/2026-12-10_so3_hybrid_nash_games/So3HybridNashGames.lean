namespace So3HybridNashGames

theorem unit_axis_triple_one : (1 : Nat) * 1 + 2 * 2 + 2 * 2 = 3 * 3 := rfl

theorem unit_axis_triple_two : (2 : Nat) * 2 + 3 * 3 + 6 * 6 = 7 * 7 := rfl

theorem trace_to_cos_identity (c : Int) : (1 + 2 * c) - 1 = 2 * c := by
  rw [Int.add_comm 1 (2 * c), Int.add_sub_cancel]

theorem frob_chordal_equivalence (c : Int) : 2 * (3 - (1 + 2 * c)) = 4 * (1 - c) := by
  have hsub : 3 - (1 + 2 * c) = 2 - 2 * c := by
    rw [Int.sub_eq_add_neg, Int.neg_add]
    have h3 : (3 : Int) = 2 + 1 := rfl
    have h1 : (1 : Int) + -1 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : (3 : Int) + (-1 + -(2 * c)) = 2 + (1 + -1) + -(2 * c) := by ac_rfl
    rw [har, h1, Int.add_zero, ← Int.sub_eq_add_neg]
  rw [hsub, Int.mul_sub, Int.mul_sub]
  have hm1 : (2 : Int) * 2 = 4 * 1 := rfl
  have hm2 : (2 : Int) * (2 * c) = 4 * c := by
    rw [← Int.mul_assoc]
    rfl
  rw [hm1, hm2]

theorem frob_norm_max_eight : (4 : Nat) * (1 + 1) = 8 := rfl

theorem frob_norm_nonneg (c : Int) (hc : c <= 1) : 0 <= 4 * (1 - c) :=
  Int.mul_nonneg (by decide) (Int.sub_nonneg.mpr hc)

theorem trace_range_lower (c : Int) (hc : -1 <= c) : -1 <= 1 + 2 * c := by
  have h2 : -2 <= 2 * c := by
    have ht : (-2 : Int) = 2 * -1 := rfl
    rw [ht]
    exact Int.mul_le_mul_of_nonneg_left hc (by decide)
  have h1 : (-1 : Int) = 1 + -2 := rfl
  rw [h1]
  exact Int.add_le_add_left h2 1

theorem trace_range_upper (c : Int) (hc : c <= 1) : 1 + 2 * c <= 3 := by
  have h2 : 2 * c <= 2 := by
    have ht : (2 : Int) = 2 * 1 := rfl
    rw [ht]
    exact Int.mul_le_mul_of_nonneg_left hc (by decide)
  have h3 : (3 : Int) = 1 + 2 := rfl
  rw [h3]
  exact Int.add_le_add_left h2 1

theorem skew_trace_zero : (0 : Int) + 0 + 0 = 0 := rfl

theorem skew_antisym_sum (a : Int) : a + -a = 0 := by
  rw [← Int.sub_eq_add_neg, Int.sub_self]

theorem cayley_denom_pos (t : Int) : 0 < 1 + t * t := by
  have ht : 0 <= t * t := match Int.le_total 0 t with
    | Or.inl h => Int.mul_nonneg h h
    | Or.inr h => by
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
  exact Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_right ht)

theorem cayley_cos_sum_norm (t : Int) :
    (1 - t * t) * (1 - t * t) + (2 * t) * (2 * t) = (1 + t * t) * (1 + t * t) := by
  have hl : (1 - t * t) * (1 - t * t) =
      1 * 1 - (1 * (t * t) + (t * t) * 1) + (t * t) * (t * t) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hcomm : (t * t) * 1 = 1 * (t * t) := Int.mul_comm _ _
    rw [hcomm, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    rw [Int.sub_eq_add_neg, Int.neg_add]
    ac_rfl
  have hr : (1 + t * t) * (1 + t * t) =
      1 * 1 + (1 * (t * t) + (t * t) * 1) + (t * t) * (t * t) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    ac_rfl
  rw [hl, hr]
  have h4 : (2 * t) * (2 * t) = 4 * (t * t) := by ac_rfl
  have h2a : 1 * (t * t) + (t * t) * 1 = 2 * (t * t) := by
    rw [Int.one_mul, Int.mul_one, ← Int.two_mul]
  rw [h4, h2a, Int.sub_eq_add_neg]
  have hsplit : -(2 * (t * t)) + 4 * (t * t) = 2 * (t * t) := by
    rw [Int.two_mul (t * t)]
    have h4def : (4 : Int) = 2 + 2 := rfl
    have h4s : 4 * (t * t) = (t * t + t * t) + (t * t + t * t) := by
      rw [h4def, Int.add_mul, Int.two_mul]
    rw [h4s, Int.neg_add]
    have z : t * t + -(t * t) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : (-(t * t) + -(t * t)) + (t * t + t * t + (t * t + t * t)) =
        (t * t + -(t * t)) + (t * t + -(t * t)) + (t * t + t * t) := by ac_rfl
    rw [har, z, Int.zero_add, Int.zero_add]
  have hre : 1 * 1 + -(2 * (t * t)) + (t * t) * (t * t) + 4 * (t * t) =
      1 * 1 + (-(2 * (t * t)) + 4 * (t * t)) + (t * t) * (t * t) := by ac_rfl
  rw [hre, hsplit]

theorem synergy_gap_strict_descent (phi_before phi_after gap : Int)
    (h : phi_before - phi_after = gap) (hg : 0 < gap) :
    phi_after < phi_before := by
  have hsub : 0 < phi_before - phi_after := by
    rw [h]
    exact hg
  exact Int.sub_pos.mp hsub

theorem hybrid_jump_decreases_potential (w c : Int) (hw : 0 < w) (hc : c < 1) :
    0 < w * (1 - c) :=
  Int.mul_pos hw (Int.sub_pos.mpr hc)

theorem weighted_potential_nonneg (w1 w2 e1 e2 : Int)
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (he1 : 0 <= e1) (he2 : 0 <= e2) :
    0 <= w1 * e1 + w2 * e2 :=
  Int.add_nonneg (Int.mul_nonneg hw1 he1) (Int.mul_nonneg hw2 he2)

theorem single_player_attitude_target : (1 : Int) - 1 = 0 := rfl

theorem potential_sum_monotone (p1 p2 q1 q2 : Int) (h1 : p1 <= q1) (h2 : p2 <= q2) :
    p1 + p2 <= q1 + q2 :=
  Int.add_le_add h1 h2

theorem auxiliary_reset_gap_positive : (7 : Nat) > 0 := Nat.succ_pos 6

theorem filter_gain_large_threshold (k kmin : Nat) (h : kmin <= k) :
    kmin + 1 <= k + 1 :=
  Nat.add_le_add_right h 1

theorem attitude_error_zero_at_ne (e : Int) (h : e = 0) : e * e = 0 := by
  rw [h]
  rfl

end So3HybridNashGames
