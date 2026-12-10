namespace HeavyTailChaoticLdp

theorem extremal_index_upper (theta : Int) (h : theta <= 1) :
    0 <= 1 - theta :=
  Int.sub_nonneg_of_le h

theorem extremal_index_complement (theta : Int) (h0 : 0 <= theta) (h1 : theta <= 1) :
    0 <= theta * (1 - theta) :=
  Int.mul_nonneg h0 (Int.sub_nonneg_of_le h1)

theorem block_error_bound_scaled (n rn wc an g2 nd : Int)
    (h1 : wc * n - an * n * rn <= 2 * g2 * rn + nd * rn) :
    wc * n - an * n * rn - (2 * g2 * rn + nd * rn) <= 0 := by
  have h0 : (2 * g2 * rn + nd * rn) + -(2 * g2 * rn + nd * rn) = 0 := by
    rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [Int.sub_eq_add_neg]
  have h2 := Int.add_le_add_right h1 (-(2 * g2 * rn + nd * rn))
  rw [h0] at h2
  exact h2

theorem limit_discrepancy_add (b1 b2 g1 ups : Int)
    (hb1 : 0 <= b1) (hb2 : 0 <= b2) (hg1 : 0 <= g1) (hups : 0 <= ups) :
    0 <= b1 + b2 + g1 + ups :=
  Int.add_nonneg (Int.add_nonneg (Int.add_nonneg hb1 hb2) hg1) hups

theorem triangle_discrepancy (a b c e1 e2 : Int)
    (h1 : a - b <= e1) (h2 : b - c <= e2) :
    a - c <= e1 + e2 := by
  have hs : (a - b) + (b - c) <= e1 + e2 := Int.add_le_add h1 h2
  have heq : (a - b) + (b - c) = a - c := by
    have hb : b + -b = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.add_assoc, ← Int.add_assoc (-b) b (-c), Int.add_comm (-b) b, hb, Int.zero_add]
  rw [heq] at hs
  exact hs

theorem pareto_square_monotone (u1 u2 : Int) (h0 : 0 <= u1) (h : u1 <= u2) :
    u1 * u1 <= u2 * u2 := by
  have h2 : 0 <= u2 := Int.le_trans h0 h
  exact Int.mul_le_mul h h h0 h2

theorem pareto_cube_monotone (u1 u2 : Int) (h0 : 0 <= u1) (h : u1 <= u2) :
    u1 * u1 * u1 <= u2 * u2 * u2 := by
  have hsq : u1 * u1 <= u2 * u2 := pareto_square_monotone u1 u2 h0 h
  have h2 : 0 <= u2 := Int.le_trans h0 h
  exact Int.mul_le_mul hsq h h0 (Int.mul_nonneg h2 h2)

theorem block_length_le_total (rn n : Nat) (h : rn <= n) :
    0 <= n - rn := by
  have _h := h
  exact Nat.zero_le (n - rn)

theorem window_interval_concat (s m l : Nat) (h1 : s <= m) (h2 : m <= l) :
    s <= l :=
  Nat.le_trans h1 h2

theorem window_length_split (s m l : Nat) (h1 : s <= m) (h2 : m <= l) :
    (m - s) + (l - m) = l - s := by
  have hsm : s + (m - s) = m := Nat.add_sub_of_le h1
  have hml : m + (l - m) = l := Nat.add_sub_of_le h2
  have hsml : s + ((m - s) + (l - m)) = s + (l - s) := by
    rw [← Nat.add_assoc, hsm, hml]
    exact (Nat.add_sub_of_le (Nat.le_trans h1 h2)).symm
  exact Nat.add_left_cancel hsml

theorem doubled_gamma2_nonneg (g2 : Int) (h : 0 <= g2) :
    0 <= 2 * g2 :=
  Int.mul_nonneg (Int.le.intro 2 rfl) h

theorem sublinear_ratio_diff (n rn : Nat) (h : rn < n) :
    0 < n - rn :=
  Nat.sub_pos_of_lt h

theorem orbit_shift_assoc (a b c : Nat) :
    (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem threshold_support_lower (y : Int) (h : 1 <= y) :
    0 < y :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl : (0 : Int) < 1) h

theorem two_gamma2_add_delta (g2 d : Int) :
    2 * g2 + d = g2 + g2 + d := by
  rw [Int.two_mul]

theorem rate_n_times_delta_nonneg (n d : Int) (hn : 0 <= n) (hd : 0 <= d) :
    0 <= n * d :=
  Int.mul_nonneg hn hd

theorem discrepancy_symm_gap (x y e : Int) (h1 : x - y <= e) (h2 : y - x <= e) :
    0 <= e + e := by
  have hs : (x - y) + (y - x) <= e + e := Int.add_le_add h1 h2
  have heq : (x - y) + (y - x) = 0 := by
    have hy : y + -y = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have hx : x + -x = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.add_assoc, ← Int.add_assoc (-y) y (-x), Int.add_comm (-y) y, hy, Int.zero_add]
    exact hx
  rw [heq] at hs
  exact hs

theorem upsilon_scale_nonneg (ut ups : Int) (h1 : 0 <= ut) (h2 : 0 <= ups) :
    0 <= ut * ups :=
  Int.mul_nonneg h1 h2

theorem exit_event_count_mono (k1 k2 : Nat) (h : k1 <= k2) :
    k1 * 1 <= k2 * 1 := by
  rw [Nat.mul_one, Nat.mul_one]
  exact h

theorem block_zero_error_identity (x : Int) : x - x = 0 :=
  Int.sub_self x

end HeavyTailChaoticLdp
