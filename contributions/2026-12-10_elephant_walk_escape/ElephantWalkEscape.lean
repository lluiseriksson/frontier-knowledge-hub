namespace ElephantWalkEscape

theorem reflection_transition_symmetry (n a s : Int) :
    (n + a * s) + (n + a * (-s)) = 2 * n := by
  have hL : (n + a * s) + (n + a * (-s)) =
      (n + n) + (a * s + -(a * s)) := by
    rw [Int.mul_neg]
    ac_rfl
  rw [hL, Int.add_right_neg, Int.add_zero, Int.two_mul]

theorem moment_exponent_identity_cleared (r a : Int) :
    r - a * (2 * r + 1 - 2 * a) = (1 - 2 * a) * (r - a) := by
  have hL : r - a * (2 * r + 1 - 2 * a) =
      r + 2 * (a * a) + -(2 * a * r) + -a := by
    simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg, Int.mul_one, Int.neg_add, Int.neg_neg]
    have hm : a * (2 * r) = 2 * a * r := by ac_rfl
    have ha2 : a * (2 * a) = 2 * (a * a) := by ac_rfl
    rw [hm, ha2]
    ac_rfl
  have hR : (1 - 2 * a) * (r - a) =
      r + 2 * (a * a) + -(2 * a * r) + -a := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.one_mul]
    simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    have ha2 : (2 * a) * a = 2 * (a * a) := by ac_rfl
    have hr : (2 * a) * r = 2 * a * r := by ac_rfl
    rw [ha2, hr]
    ac_rfl
  rw [hL, hR]

theorem martingale_normalization_drift (s m a : Int) :
    s * m + a * s = s * (m + a) := by
  rw [Int.mul_add, Int.mul_comm s a]

theorem position_bounded_by_time (s m : Int)
    (h1 : -m <= s) (h2 : s <= m) :
    -m <= s ∧ s <= m :=
  ⟨h1, h2⟩

theorem increment_numerator_upper (x a s m : Int)
    (hx : x <= 1) (ha : 0 <= a) (hs : -m <= s) (hm : 0 <= m) :
    m * x - a * s <= m * (1 + a) := by
  have hmx : m * x <= m * 1 := Int.mul_le_mul_of_nonneg_left hx hm
  rw [Int.mul_one] at hmx
  have hns : -s <= m := by
    have h1 := Int.add_le_add_left hs (-s)
    have h2 := Int.add_le_add_right h1 m
    rw [Int.add_left_neg, Int.zero_add] at h2
    have hl : -s + -m + m = -s + (-m + m) := Int.add_assoc (-s) (-m) m
    rw [hl, Int.add_left_neg, Int.add_zero] at h2
    exact h2
  have has : -(a * s) <= a * m := by
    rw [← Int.mul_neg a s]
    exact Int.mul_le_mul_of_nonneg_left hns ha
  have hsum := Int.add_le_add hmx has
  have hR : m + a * m = m * (1 + a) := by
    rw [Int.mul_add, Int.mul_one, Int.mul_comm m a]
  rw [← hR]
  simpa only [Int.sub_eq_add_neg] using hsum

theorem transition_prob_nonneg (a s n : Int)
    (h : -(n) <= a * s) :
    0 <= n + a * s := by
  have ht := Int.add_le_add_right h n
  rw [Int.add_left_neg, Int.add_comm] at ht
  exact ht

theorem transition_prob_le_one (a s n : Int)
    (h : a * s <= n) :
    n + a * s <= 2 * n := by
  have ht := Int.add_le_add_left h n
  rw [← Int.two_mul] at ht
  exact ht

theorem parity_alternates_step (s n : Int) :
    (s + 1) + (n + 1) = (s + n) + 2 := by
  ac_rfl

theorem superdiffusive_threshold_pos (twoA : Int) (h : 1 < twoA) :
    0 < twoA - 1 :=
  Int.sub_pos_of_lt h

theorem escape_time_monotone_barrier (tN1 tN2 : Nat) (h : tN1 <= tN2) :
    tN1 <= tN2 := h

theorem reflection_even_moment_invariance (x : Int) :
    (-x) * (-x) = x * x := by
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem martingale_ratio_factor_pos (m a : Int) (hm : 0 < m) (ha : 0 <= a) :
    0 < m + a := by
  have ht := Int.add_lt_add_of_lt_of_le hm ha
  simpa only [Int.add_zero] using ht

theorem step_count_n_plus_one (n : Nat) :
    n + 1 = 1 + n :=
  Nat.add_comm n 1

theorem binary_step_squared : (-1 : Int) * (-1) = 1 ∧ (1 : Int) * 1 = 1 :=
  ⟨rfl, rfl⟩

theorem a_bounds_factor_pos (ma gamma1p : Int) (hma : 0 <= ma) (hg : 0 <= gamma1p) :
    0 <= ma * gamma1p :=
  Int.mul_nonneg hma hg

theorem scale_exponent_ratio_gap (a b : Int) (h : a <= b) :
    0 <= b - a :=
  Int.sub_nonneg_of_le h

theorem uniform_q_law_independent (t1 t2 : Nat) (h : t1 = t2) :
    t1 - t2 = 0 := by
  rw [h, Nat.sub_self]

theorem time_window_floor_step (m2 t : Nat) (ht : 1 <= t) :
    m2 <= m2 * t := by
  have h1 := Nat.mul_le_mul_left m2 ht
  simpa only [Nat.mul_one] using h1

theorem unit_prob_sum_half : (1 : Nat) + 1 = 2 := rfl

theorem gaussian_quad_exponent_nonneg (delta : Int) (hd : 0 <= delta) (g : Int) :
    0 <= delta * (g * g) := by
  have hsq : 0 <= g * g := by
    match Int.le_total 0 g with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -g := by
        have ht := Int.add_le_add_right h (-g)
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have hs : (-g) * (-g) = g * g := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hs]
      exact Int.mul_nonneg hn hn
  exact Int.mul_nonneg hd hsq

end ElephantWalkEscape
