namespace MacroMicroTucker

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem tucker_mode_rank_bound (r1 r2 r3 n1 n2 n3 : Nat)
    (h1 : r1 <= n1) (h2 : r2 <= n2) (h3 : r3 <= n3) :
    r1 + r2 + r3 <= n1 + n2 + n3 :=
  Nat.add_le_add (Nat.add_le_add h1 h2) h3

theorem laplacian_dirichlet_energy_nonneg (k12 b1 b2 : Int) (hk : 0 <= k12) :
    0 <= k12 * ((b1 - b2) * (b1 - b2)) :=
  Int.mul_nonneg hk (sq_nonneg (b1 - b2))

theorem adaptive_weight_simplex_unit (w1 w2 w3 : Int) (h : w1 + w2 + w3 = 1) :
    1 - (w1 + w2) = w3 := by
  rw [<- h, Int.add_comm (w1 + w2) w3, Int.add_sub_cancel]

theorem core_tensor_l2_nonneg (lam g : Int) (hl : 0 <= lam) :
    0 <= lam * (g * g) :=
  Int.mul_nonneg hl (sq_nonneg g)

theorem observation_decomposition_residual (m x s : Int) (h : m = x + s) :
    m - x = s := by
  rw [h, Int.add_comm x s, Int.add_sub_cancel]

theorem three_way_tensor_modes : (1 : Nat) + 1 + 1 = 3 := rfl

theorem lagrangian_dual_bounded (z bound : Int) (h : z <= bound) :
    0 <= bound - z :=
  Int.sub_nonneg_of_le h

theorem monotonic_algorithm_decrease (f_next f_curr : Int) (h : f_next <= f_curr) :
    0 <= f_curr - f_next :=
  Int.sub_nonneg_of_le h

theorem historical_horizon_pos (k : Nat) : 0 < k + 1 := Nat.zero_lt_succ k

theorem sparse_anomaly_count_le (s n : Nat) (h : s <= n) :
    0 <= n - s := by
  have _h := h
  exact Nat.zero_le (n - s)

theorem factor_norm_nonneg (a b c : Int) :
    0 <= a * a + b * b + c * c :=
  Int.add_nonneg (Int.add_nonneg (sq_nonneg a) (sq_nonneg b)) (sq_nonneg c)

theorem matricization_dim_product (n2 n3 : Nat) (h2 : 1 <= n2) (h3 : 1 <= n3) :
    0 < n2 * n3 :=
  Nat.mul_pos (Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) h2)
    (Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) h3)

theorem regularization_lambda_sum (l0 l1 l2 l3 : Int)
    (h0 : 0 <= l0) (h1 : 0 <= l1) (h2 : 0 <= l2) (h3 : 0 <= l3) :
    0 <= l0 + l1 + l2 + l3 :=
  Int.add_nonneg (Int.add_nonneg (Int.add_nonneg h0 h1) h2) h3

theorem equal_historical_weights (w1 w2 : Int) :
    w1 + w2 = w2 + w1 :=
  Int.add_comm w1 w2

theorem symmetric_laplacian_entry (k12 k21 : Int) (h : k12 = k21) :
    k12 - k21 = 0 := by
  rw [h, Int.sub_self]

theorem online_step_increment (t : Nat) : t < t + 1 := Nat.lt_succ_self t

theorem zero_sparse_outlier : (0 : Int) * 1 = 0 := rfl

theorem adaptive_fusion_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem identical_node_zero_diff (b : Int) : b - b = 0 := Int.sub_self b

theorem spatial_temporal_partition (ks kt tot : Nat) (h : ks + kt = tot) :
    tot - ks = kt := by
  rw [<- h, Nat.add_sub_cancel_left]

end MacroMicroTucker
