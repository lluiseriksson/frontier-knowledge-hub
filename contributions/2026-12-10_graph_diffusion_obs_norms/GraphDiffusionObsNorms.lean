namespace GraphDiffusionObsNorms

theorem residual_certificate_bound (err res alpha : Int)
    (h : alpha * err <= res) (ha : 0 <= alpha) :
    0 <= res - alpha * err := by
  have _ha := ha
  exact Int.sub_nonneg_of_le h

theorem critical_gap_positive (s a n : Int)
    (hs : 0 < s) (ha : a < 1) (hn : 0 < n) :
    0 < s * (1 - a) * n :=
  Int.mul_pos (Int.mul_pos hs (Int.sub_pos_of_lt ha)) hn

theorem tail_geometry_lp_step (p eta : Int)
    (hp : 0 <= p) (hpe : p <= eta) :
    p * p <= eta * p :=
  Int.mul_le_mul_of_nonneg_right hpe hp

theorem teleport_complement_pos (a : Int) (ha : a < 1) :
    0 < 1 - a :=
  Int.sub_pos_of_lt ha

theorem stationary_simplex_sum (p0 p1 p2 : Int) (h : p0 + p1 + p2 = 1) :
    1 - (p0 + p1) = p2 := by
  rw [<- h, Int.add_comm (p0 + p1) p2, Int.add_sub_cancel]

theorem bernoulli_delta_margin (d : Int) (hd0 : 0 < d) (hd1 : d <= 1) :
    0 <= 1 - d := by
  have _hd0 := hd0
  exact Int.sub_nonneg_of_le hd1

theorem linear_diffusion_weights_sum (w1 w2 : Int) (h : w1 + w2 = 1) :
    1 - w1 = w2 := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem kappa_alpha_positive (a : Int) (ha0 : 0 <= a) (ha1 : a < 1) :
    0 < (1 - a) * (3 - 2 * a) := by
  have h1 : 0 < 1 - a := Int.sub_pos_of_lt ha1
  have h2a : 2 * a < 2 := by
    have hm := Int.mul_lt_mul_of_pos_left ha1 (Int.le.intro 1 rfl : (0 : Int) < 2)
    rw [Int.mul_one] at hm
    exact hm
  have h2 : 0 < 3 - 2 * a := by
    have hlt : 2 * a < 3 := Int.lt_trans h2a (Int.le.intro 0 rfl : (2 : Int) < 3)
    exact Int.sub_pos_of_lt hlt
  have _ha0 := ha0
  exact Int.mul_pos h1 h2

theorem support_cardinality_le_n (k n : Nat) (h : k <= n) :
    0 <= n - k := by
  have _h := h
  exact Nat.zero_le (n - k)

theorem vertex_count_four_or_more (n : Nat) (hn : 4 <= n) :
    0 < n :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 3) hn

theorem exact_fixed_point_zero_residual (p : Int) :
    p - p = 0 :=
  Int.sub_self p

theorem pair_mismatch_gap_nonneg (m d : Int) (hm : 0 <= m) (hd : 0 <= d) :
    0 <= m * d :=
  Int.mul_nonneg hm hd

theorem random_walk_length_step (l : Nat) : l < l + 1 := Nat.lt_succ_self l

theorem norm_exponent_order (p : Nat) (hp : 1 <= p) :
    0 < p :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hp

theorem l1_phase_query_linear (n : Nat) :
    n + n = 2 * n := by
  rw [Nat.two_mul]

theorem query_budget_partition (q1 q2 tot : Nat) (h : q1 + q2 = tot) :
    tot - q1 = q2 := by
  rw [<- h, Nat.add_sub_cancel_left]

theorem high_vs_low_state_gap (ph pl : Int) (h : pl <= ph) :
    0 <= ph - pl :=
  Int.sub_nonneg_of_le h

theorem concentration_error_factor (w : Int) (hw : 0 <= w) :
    0 <= 4 * w :=
  Int.mul_nonneg (Int.le.intro 4 rfl) hw

theorem variance_concentration_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem zero_mismatch_zero_err : (0 : Int) * 1 = 0 := rfl

end GraphDiffusionObsNorms
