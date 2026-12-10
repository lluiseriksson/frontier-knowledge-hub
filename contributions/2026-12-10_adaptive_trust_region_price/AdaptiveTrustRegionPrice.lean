namespace AdaptiveTrustRegionPrice

theorem pigeonhole_two_buckets (s0 s1 tot : Int)
    (hsum : s0 + s1 <= tot)
    (h0 : tot < 2 * s0) (h1 : tot < 2 * s1) :
    False := by
  have hlt1 : tot + tot < 2 * s0 + 2 * s1 := Int.add_lt_add h0 h1
  have hle1 : 2 * s0 + 2 * s1 <= 2 * tot := by
    have hmul : 2 * (s0 + s1) <= 2 * tot :=
      Int.mul_le_mul_of_nonneg_left hsum (Int.le.intro 2 rfl : (0 : Int) <= 2)
    rw [Int.mul_add] at hmul
    exact hmul
  have hlt2 : tot + tot < 2 * tot := Int.lt_of_lt_of_le hlt1 hle1
  rw [← Int.two_mul] at hlt2
  exact Int.lt_irrefl (2 * tot) hlt2

theorem ratio_averaging_scaled (sn sig two_n m : Int)
    (h : m * sn <= two_n * sig) :
    0 <= two_n * sig - m * sn :=
  Int.sub_nonneg_of_le h

theorem construction_gap_upper (d n eps2 b : Int)
    (hd : 0 <= d) (hn : 0 <= n) (he : 0 <= eps2) (hb : 0 <= b) :
    0 <= d + (4 * (n + 2) * eps2) + b :=
  Int.add_nonneg (Int.add_nonneg hd (Int.mul_nonneg (Int.mul_nonneg (Int.le.intro 4 rfl) (Int.add_nonneg hn (Int.le.intro 2 rfl))) he)) hb

theorem trust_region_shrink_upper (delta : Int) (h : 0 <= delta) :
    delta <= 2 * delta := by
  rw [Int.two_mul]
  exact Int.le_add_of_nonneg_right h

theorem trust_region_cap_min (gdel dmax : Int) (h : dmax <= gdel) :
    0 <= gdel - dmax :=
  Int.sub_nonneg_of_le h

theorem kkt_complementarity_zero (lam diff : Int)
    (h : lam = 0) :
    lam * diff = 0 := by
  rw [h, Int.zero_mul]

theorem kkt_active_boundary (lam diff : Int)
    (h : diff = 0) :
    lam * diff = 0 := by
  rw [h, Int.mul_zero]

theorem mandatory_acceptance_step : (1 : Int) <= 1 := Int.le_refl 1

theorem cutoff_endpoint_diff : (1 : Int) - 0 = 1 := rfl

theorem piece_interval_ordered (n : Nat) :
    n < n + 1 :=
  Nat.lt_succ_self n

theorem hessian_norm_nonneg (b err : Int) (hb : 0 <= b) (he : 0 <= err) :
    0 <= b + err :=
  Int.add_nonneg hb he

theorem lip_constant_monotone (l1 l2 : Int) (h : l1 <= l2) :
    0 <= l2 - l1 :=
  Int.sub_nonneg_of_le h

theorem ratio_halving_step (k : Nat) :
    k + 1 = 1 + k :=
  Nat.add_comm k 1

theorem step_norm_le_radius (s delta : Int) (h : s <= delta) :
    0 <= delta - s :=
  Int.sub_nonneg_of_le h

theorem adaptivity_overhead_pos (m : Nat) :
    0 < m + 1 :=
  Nat.succ_pos m

theorem dual_cutoff_symmetry (t : Int) :
    t + (1 - t) = 1 := by
  rw [Int.sub_eq_add_neg, Int.add_comm t (1 + -t), Int.add_assoc, Int.add_comm (-t) t]
  have ht : t + -t = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [ht, Int.add_zero]

theorem iteration_budget_add (n1 n2 : Nat) :
    n1 + n2 = n2 + n1 :=
  Nat.add_comm n1 n2

theorem step_curvature_product (h s : Int) (hh : 0 <= h) (hs : 0 <= s) :
    0 <= h * s :=
  Int.mul_nonneg hh hs

theorem oracle_oracle_horizon (k1 k2 k3 : Nat) :
    (k1 + k2) + k3 = k1 + (k2 + k3) :=
  Nat.add_assoc k1 k2 k3

theorem perfect_agreement_slack (rho : Int) (h : 1 <= rho) :
    0 <= rho - 1 :=
  Int.sub_nonneg_of_le h

end AdaptiveTrustRegionPrice
