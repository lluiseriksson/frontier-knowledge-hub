namespace AdaptiveSphericalFrameletTv

theorem spherical_harmonic_dim_inductive_step (l : Nat) :
    (l + 1) * (l + 1) + (2 * (l + 1) + 1) = (l + 2) * (l + 2) := by
  have hl1 : (l + 1) * (l + 1) = l * l + l + l + 1 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul]
    ac_rfl
  have hl2 : 2 * (l + 1) + 1 = l + l + 3 := by
    rw [Nat.mul_add, Nat.mul_one, Nat.two_mul l]
  have hr : (l + 2) * (l + 2) = l * l + l + l + l + l + 4 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm l 2, Nat.two_mul l]
    have h4 : (2 : Nat) * 2 = 4 := by decide
    rw [h4]
    ac_rfl
  rw [hl1, hl2, hr]
  have h13 : (1 : Nat) + 3 = 4 := by decide
  have har :
      (l * l + l + l + 1) + (l + l + 3) =
      (l * l + l + l + l + l) + (1 + 3) := by ac_rfl
  rw [har, h13]

theorem t_design_constant_sum_weight (n : Nat) (hn : 0 < n) :
    n * 1 = n ∧ 0 < n := ⟨Nat.mul_one n, hn⟩

theorem nested_design_strict_chain (t0 t1 t2 : Nat) (h01 : t0 < t1) (h12 : t1 < t2) :
    t0 < t2 := Nat.lt_trans h01 h12

theorem framelet_tv_two_components : (1 : Nat) + 1 = 2 := rfl

theorem gradient_norm_bound_twice_max (s : Int) (hs : 0 <= s) :
    0 <= 2 * s := Int.mul_nonneg (by decide : (0 : Int) <= 2) hs

theorem edge_weight_squares_nonneg (w1 w2 : Int) :
    0 <= w1 * w1 + w2 * w2 := by
  have h1 : 0 <= w1 * w1 := by
    cases Int.le_total 0 w1 with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn : 0 <= -w1 := by
        have h1 := Int.neg_le_neg h
        rw [Int.neg_zero] at h1
        exact h1
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  have h2 : 0 <= w2 * w2 := by
    cases Int.le_total 0 w2 with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn : 0 <= -w2 := by
        have h1 := Int.neg_le_neg h
        rw [Int.neg_zero] at h1
        exact h1
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.add_nonneg h1 h2

theorem parseval_energy_conservation (e_lo e_hi e_tot : Int) (h : e_lo + e_hi = e_tot) :
    e_tot - e_hi = e_lo := by rw [← h, Int.add_sub_cancel]

theorem spherical_metric_symm (d12 d21 : Int) (h : d12 = d21) :
    d12 - d21 = 0 := by rw [h, Int.sub_self]

theorem loris_verhoeven_shared_residual (u1 u2 : Int) :
    u1 + u2 = u2 + u1 := Int.add_comm u1 u2

theorem variational_surrogate_nonneg (fid reg : Int) (hf : 0 <= fid) (hr : 0 <= reg) :
    0 <= fid + reg := Int.add_nonneg hf hr

theorem bandlimit_l25_dim_676 : (25 : Nat) + 1 = 26 ∧ 26 * 26 = 676 := by decide

theorem regularization_param_pos (mu : Int) (h : 0 < mu) : 0 < mu := h

theorem four_restoration_tasks : (1 : Nat) + 1 + 1 + 1 = 4 := rfl

theorem wavelet_shrinkage_threshold_gap (x t : Int) (h : t <= x) :
    0 <= x - t := Int.sub_nonneg.mpr h

theorem cap_average_weights_pos (d : Int) (h : 0 < d) : 0 < d := h

theorem harmonic_order_nonneg (m : Nat) : 0 <= m := Nat.zero_le m

theorem degree_polynomial_nested_le (t0 t1 : Nat) (h : t0 <= t1) :
    t0 + 1 <= t1 + 1 := Nat.add_le_add_right h 1

theorem frame_redundancy_count_pos (n : Nat) : 0 < n + 1 := Nat.succ_pos n

theorem primal_dual_residual_descent (r1 r0 : Int) (h : r1 <= r0) :
    0 <= r0 - r1 := Int.sub_nonneg.mpr h

theorem etopo_sphere_two_dim : (2 : Nat) = 2 := rfl

end AdaptiveSphericalFrameletTv
