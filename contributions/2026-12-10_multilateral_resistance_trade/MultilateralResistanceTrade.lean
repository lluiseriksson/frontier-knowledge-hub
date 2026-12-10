namespace MultilateralResistanceTrade

theorem lipschitz_error_geometric_sum (k e : Int)
    (hk : 0 <= k) (he : 0 <= e) :
    0 <= (k * k + k + 1) * e :=
  Int.mul_nonneg
    (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg hk hk) hk) (Int.le.intro 1 rfl))
    he

theorem lipschitz_step_expand (k e prev : Int) (hk : 0 <= k) (hprev : 0 <= prev) (he : 0 <= e) :
    0 <= k * prev + e :=
  Int.add_nonneg (Int.mul_nonneg hk hprev) he

theorem mr_bilateral_symmetry (p pi : Int) (h : p = pi) :
    p - pi = 0 := by
  rw [h, Int.sub_self]

theorem gravity_weight_pos (y e t : Int) (hy : 0 < y) (he : 0 < e) (ht : 0 < t) :
    0 < y * e * t :=
  Int.mul_pos (Int.mul_pos hy he) ht

theorem attention_alpha_complement (a1 a2 : Int) (h : a1 + a2 = 1) :
    1 - a1 = a2 := by
  rw [← h, Int.add_comm a1 a2, Int.add_sub_cancel]

theorem nsr_ratio_denom_pos (d : Int) (h : 0 < d) :
    0 < d + 0 := by
  rw [Int.add_zero]
  exact h

theorem depth_error_monotone (e1 e2 k : Int) (hk : 0 <= k) (h : e1 <= e2) :
    k * e1 <= k * e2 :=
  Int.mul_le_mul_of_nonneg_left h hk

theorem elasticity_sigma_gt_one (s : Nat) (h : 2 <= s) :
    1 <= s - 1 := by
  have hs : s = (s - 2) + 2 := (Nat.sub_add_cancel h).symm
  rw [hs]
  exact Nat.succ_le_succ (Nat.zero_le (s - 2))

theorem message_passing_hops (l : Nat) :
    l < l + 1 :=
  Nat.lt_succ_self l

theorem trade_flow_pos_log (x : Nat) :
    1 <= 1 + x :=
  Nat.le_add_right 1 x

theorem bilateral_cost_symm (tij tji : Int) (h : tij = tji) :
    tij - tji = 0 := by
  rw [h, Int.sub_self]

theorem price_index_pos (p : Int) (h : 0 < p) :
    0 < p * p :=
  Int.mul_pos h h

theorem leaky_relu_slope_bound (a b : Int) (h : a <= b) :
    0 <= b - a :=
  Int.sub_nonneg_of_le h

theorem edge_count_add (e1 e2 : Nat) :
    e1 + e2 = e2 + e1 :=
  Nat.add_comm e1 e2

theorem gdp_world_total (y1 y2 yw : Int) (hy2 : 0 <= y2) (h : y1 + y2 = yw) :
    y1 <= yw := by
  have hle : y1 <= y1 + y2 := Int.le_add_of_nonneg_right hy2
  rw [h] at hle
  exact hle

theorem multi_layer_budget_assoc (a b c : Nat) :
    (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem equilibrium_residual_zero (r : Int) :
    r - r = 0 :=
  Int.sub_self r

theorem aggregation_neighbors_pos (n : Nat) :
    0 < n + 1 :=
  Nat.succ_pos n

theorem spillover_sum_shift (s d : Int) :
    (s + d) - d = s :=
  Int.add_sub_cancel s d

theorem zero_trade_zero_weight (w : Int) :
    (0 : Int) * w = 0 :=
  Int.zero_mul w

end MultilateralResistanceTrade
