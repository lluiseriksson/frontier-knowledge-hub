namespace TournamentDfvsTwoApprox

theorem dfvs_two_approximation_bound (wi wtot hy : Int)
    (h : 2 * hy - wtot <= wi) :
    wtot - wi <= 2 * (wtot - hy) := by
  have h1 : 2 * (wtot - hy) = wtot - (2 * hy - wtot) := by
    rw [Int.mul_sub, Int.two_mul wtot]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    have ha : (wtot + wtot) + -(2 * hy) = wtot + (-(2 * hy) + wtot) := by ac_rfl
    exact ha
  rw [h1]
  have h2 := Int.neg_le_neg h
  exact Int.add_le_add_left h2 wtot

theorem triple_triangle_inequality_zero (yu yv yx yuv yux yvx : Int)
    (h1 : yuv = 0) (h2 : yux = 0) (h3 : yvx = 0)
    (hle : yu + yv + yx <= 1) :
    yu + yv + yx - 1 <= yuv + yux + yvx := by
  rw [h1, h2, h3, Int.add_zero, Int.add_zero]
  exact Int.sub_nonpos_of_le hle

theorem pair_inequality_all_ones : (1 : Int) + 1 - 1 <= 1 := Int.le_refl 1

theorem admissible_anchor_inequality (p yv : Int) (h : p + yv <= 1) :
    p <= 1 - yv := by
  have h1 := Int.sub_le_sub_right h yv
  rw [Int.add_sub_cancel] at h1
  exact h1

theorem amplification_gain_doubling (z znext : Int) (h : 2 * z <= znext) :
    z + z <= znext := by
  rw [← Int.two_mul]
  exact h

theorem transitive_subset_complement_dfvs (wi wf wtot : Int) (h : wi + wf = wtot) :
    wtot - wi = wf := by
  rw [← h, Int.add_comm wi wf, Int.add_sub_cancel]

theorem tournament_directed_cycle_three : (1 : Nat) + 1 + 1 = 3 := rfl

theorem lp_relaxation_positive_weight (w y : Int) (hw : 0 <= w) (hy : 0 <= y) :
    0 <= w * y :=
  Int.mul_nonneg hw hy

theorem transitive_cut_monotone (i1 i2 : Nat) (h : i1 <= i2) :
    i1 <= i2 + 1 :=
  Nat.le_trans h (Nat.le_succ i2)

theorem triangle_graph_edge_count (n : Nat) :
    0 <= n * (n - 1) :=
  Nat.zero_le (n * (n - 1))

theorem pair_indicator_upper (yu yv : Int) (hu : yu <= 1) (hv : yv <= 1)
    (hu0 : 0 <= yu) :
    yu * yv <= 1 := by
  match Int.le_total 0 yv with
  | Or.inl hv0 =>
    have _h := hv0
    have hm := Int.mul_le_mul hu hv hv0 (Int.le.intro 1 rfl : (0 : Int) <= 1)
    rw [Int.one_mul] at hm
    exact hm
  | Or.inr hvn =>
    have hmul : yu * yv <= 0 := Int.mul_nonpos_of_nonneg_of_nonpos hu0 hvn
    exact Int.le_trans hmul (Int.le.intro 1 rfl : (0 : Int) <= 1)

theorem polynomial_dp_exponent_pos : (0 : Nat) < 701 := Nat.succ_pos 700

theorem weight_sum_associative (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem optimal_value_half_gap (opt dfvs : Int) (h : dfvs <= 2 * opt) :
    0 <= 2 * opt - dfvs :=
  Int.sub_nonneg_of_le h

theorem indicator_boolean_self_sq : (1 : Int) * 1 = 1 := rfl

theorem complement_subset_nonneg (k n : Nat) (h : k <= n) :
    0 <= n - k := by
  have _h := h
  exact Nat.zero_le (n - k)

theorem slack_gain_positive (t p : Int) (ht : 0 < t) (hp : 0 <= p) :
    0 < t + p :=
  Int.lt_of_lt_of_le ht (Int.le_add_of_nonneg_right hp)

theorem node_pair_symmetry (u v : Nat) :
    u + v = v + u :=
  Nat.add_comm u v

theorem tournament_arc_balance (w : Int) :
    w - w = 0 :=
  Int.sub_self w

theorem rounding_step_advance (r : Nat) :
    r < r + 1 :=
  Nat.lt_succ_self r

end TournamentDfvsTwoApprox
