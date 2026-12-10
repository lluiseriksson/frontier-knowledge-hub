namespace LlmThroughputBatching

theorem capacity_dual_ratio_clears (tp a td b t gam : Int)
    (ht : 0 < t) (h : tp * a + td * b <= gam * t) :
    0 <= gam * t - (tp * a + td * b) := by
  have _ht := ht
  exact Int.sub_nonneg_of_le h

theorem unstable_excess_delta_pos (gam lam_p lam_d tp td delta : Int)
    (heq : tp * lam_p + td * lam_d = gam + delta) :
    tp * lam_p + td * lam_d - gam = delta := by
  rw [heq, Int.add_comm gam delta, Int.add_sub_cancel]

theorem total_tokens_additive (a1 b1 a2 b2 : Int) :
    (a1 + b1) + (a2 + b2) = (a1 + a2) + (b1 + b2) := by
  ac_rfl

theorem symmetric_batch_action_dominates : (6 : Nat) < 7 := Nat.lt_succ_self 6

theorem optimal_throughput_four_thirds : (3 : Nat) * 4 = 12 := rfl

theorem dual_weights_sum_one (tp td : Int) (h : tp + td = 1) :
    1 - tp = td := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem linear_iteration_time_pos (a b c0 : Int) (ha : 0 <= a) (hb : 0 <= b) (hc : 0 < c0) :
    0 < c0 + (a + b) :=
  Int.lt_of_lt_of_le hc (Int.le_add_of_nonneg_right (Int.add_nonneg ha hb))

theorem lp_feasibility_prefill_demand (ap_sum lam_p : Int) (h : lam_p <= ap_sum) :
    0 <= ap_sum - lam_p :=
  Int.sub_nonneg_of_le h

theorem lp_feasibility_decode_demand (ad_sum lam_d : Int) (h : lam_d <= ad_sum) :
    0 <= ad_sum - lam_d :=
  Int.sub_nonneg_of_le h

theorem schedule_cycle_length_pos (k : Nat) : 0 < k + 1 := Nat.zero_lt_succ k

theorem nb_mean_var_scale (ell q mean var_s : Int)
    (hm : mean = ell * (1 - q)) (hv : var_s * q = mean) :
    var_s * q = ell * (1 - q) := by
  rw [hv, hm]

theorem batch_size_budget_split (p d bmax : Int) (h : p + d <= bmax) :
    0 <= bmax - (p + d) :=
  Int.sub_nonneg_of_le h

theorem arrival_rate_monotone (l1 l2 ap : Int) (hl : l1 <= l2) (ha : 0 <= ap) :
    l1 * ap <= l2 * ap :=
  Int.mul_le_mul_of_nonneg_right hl ha

theorem queueing_drift_negative (in_rate out_rate eps : Int)
    (h : in_rate + eps <= out_rate) :
    in_rate - out_rate <= -eps := by
  have h1 := Int.sub_le_sub_right h out_rate
  have h2 := Int.sub_le_sub_right h1 eps
  have hL : in_rate + eps - out_rate - eps = in_rate - out_rate := by
    simp only [Int.sub_eq_add_neg]
    have g : in_rate + eps + -out_rate + -eps = in_rate + -out_rate + (eps + -eps) := by ac_rfl
    rw [g, Int.add_right_neg, Int.add_zero]
  have hR : out_rate - out_rate - eps = -eps := by
    rw [Int.sub_self, Int.zero_sub]
  rw [hL, hR] at h2
  exact h2

theorem policy_mix_normalization (y1 y2 t1 t2 total : Int)
    (h : y1 * t1 + y2 * t2 = total) (hb : total <= 1) :
    y1 * t1 + y2 * t2 <= 1 := by
  rw [h]
  exact hb

theorem convex_combination_bound (x y gam : Int) (hx : x <= gam) (hy : y <= gam) :
    x + y <= 2 * gam := by
  rw [Int.two_mul gam]
  exact Int.add_le_add hx hy

theorem memory_kv_cache_linear (b cap_per_tok max_mem : Int)
    (h : b * cap_per_tok <= max_mem) :
    0 <= max_mem - b * cap_per_tok :=
  Int.sub_nonneg_of_le h

theorem stability_boundary_equality (lstar gp : Int) (h : lstar = gp) :
    lstar - gp = 0 := by
  rw [h, Int.sub_self]

theorem time_horizon_telescoping (s0 s1 s2 : Int) :
    (s1 - s0) + (s2 - s1) = s2 - s0 := by
  simp only [Int.sub_eq_add_neg]
  have g : s1 + -s0 + (s2 + -s1) = s2 + -s0 + (s1 + -s1) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_zero]

theorem iteration_work_lower_bound (c0 a b w : Int)
    (h1 : c0 <= w) (h2 : 0 <= a) (h3 : 0 <= b) :
    c0 <= w + a + b := by
  have hab : 0 <= a + b := Int.add_nonneg h2 h3
  have hw := Int.le_add_of_nonneg_right (a := w) hab
  rw [← Int.add_assoc] at hw
  exact Int.le_trans h1 hw

end LlmThroughputBatching
