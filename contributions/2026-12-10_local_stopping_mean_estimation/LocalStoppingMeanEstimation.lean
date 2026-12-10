namespace LocalStoppingMeanEstimation

theorem isolated_lb_scaled (m lam H w S : Int)
    (h : 3 * m * (lam + H) <= 160 * w * S) :
    0 <= 160 * w * S - 3 * m * (lam + H) :=
  Int.sub_nonneg_of_le h

theorem directed_lb_scaled (m lam n H w S : Int)
    (h : 3 * (m * lam + n * H) <= 320 * w * S) :
    0 <= 320 * w * S - 3 * (m * lam + n * H) :=
  Int.sub_nonneg_of_le h

theorem shared_excess_nonneg (te t0 : Int) (h : t0 <= te) :
    0 <= te - t0 :=
  Int.sub_nonneg_of_le h

theorem matched_advantage_nonneg (q1 q0 s : Int)
    (hq : q0 <= q1) (hs : 0 <= s) :
    0 <= (q1 - q0) * s :=
  Int.mul_nonneg (Int.sub_nonneg_of_le hq) hs

theorem block_sum_partition (b1 b2 b3 m : Nat) (h : b1 + b2 + b3 = m) :
    b1 + b2 <= m := by
  have h1 : b1 + b2 <= b1 + b2 + b3 := Nat.le_add_right (b1 + b2) b3
  rw [h] at h1
  exact h1

theorem stopping_count_monotone (m c1 c2 : Nat) (h : c1 <= c2) :
    m + c1 <= m + c2 :=
  Nat.add_le_add_left h m

theorem isolated_barrier_gap (m s1 s2 : Int) (h : s2 <= s1) :
    m + s2 <= m + s1 :=
  Int.add_le_add_left h m

theorem marginal_complement_nonneg (den num : Int) (h : num <= den) :
    0 <= den - num :=
  Int.sub_nonneg_of_le h

theorem sample_budget_add (a b c d : Nat) (h1 : a <= c) (h2 : b <= d) :
    a + b <= c + d :=
  Nat.add_le_add h1 h2

theorem feedback_entropy_split (m lam n H : Int) :
    3 * (m * lam + n * H) = 3 * (m * lam) + 3 * (n * H) :=
  Int.mul_add 3 (m * lam) (n * H)

theorem shared_cost_decomposition (d t0 qsum rem : Int)
    (h1 : 0 <= d * t0) (h2 : 0 <= qsum) (h3 : 0 <= rem) :
    0 <= d * t0 + qsum + rem :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem isolated_vs_directed_denom : (2 : Nat) * 160 = 320 := rfl

theorem two_factor_entropy_sum (lam H : Int) :
    3 * (lam + H) = 3 * lam + 3 * H :=
  Int.mul_add 3 lam H

theorem positive_width_scale (w : Nat) : 0 < 160 * (w + 1) := by
  exact Nat.mul_pos (Nat.succ_pos 159) (Nat.succ_pos w)

theorem total_blocks_identity (b1 b2 m : Nat) (h : b1 + b2 = m) :
    b2 + b1 = m := by
  rw [Nat.add_comm]
  exact h

theorem matched_sum_shift (s1 s2 d : Int) (h : s1 <= s2) :
    s1 + d <= s2 + d :=
  Int.add_le_add_right h d

theorem barrier_time_monotone (t0 te : Int) (d : Int) (hd : 0 <= d) (ht : t0 <= te) :
    d * t0 <= d * te :=
  Int.mul_le_mul_of_nonneg_left ht hd

theorem isolated_slack_add (x y : Int) (hx : 0 <= x) (hy : 0 <= y) :
    0 <= x + y :=
  Int.add_nonneg hx hy

theorem double_sample_scale (s : Int) :
    s + s = 2 * s := by
  rw [Int.two_mul]

theorem zero_cost_when_zero_sum (d : Int) :
    d * 0 = 0 :=
  Int.mul_zero d

end LocalStoppingMeanEstimation
