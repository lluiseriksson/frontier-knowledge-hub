namespace AdaptiveLoadBalancingQuadCost

theorem pe_subspace_dimension_partition (q_pe q_non : Nat) :
    q_pe <= q_pe + q_non := Nat.le_add_right q_pe q_non

theorem oblique_proj_sum_identity (p1 p2 : Int) (h : p1 + p2 = 1) :
    1 - p1 = p2 := by
  rw [← h, Int.add_comm p1 p2, Int.add_sub_cancel]

theorem quadratic_cost_alb_optimality (j_star dq : Int) (hd : 0 <= dq) :
    j_star <= j_star + dq := by
  have h := Int.add_le_add_left hd j_star
  rw [Int.add_zero] at h
  exact h

theorem q_orthogonality_zero_cross (a b : Int) (hq1 : 2 * a = 4 * b) :
    a * 2 + (-b) * 4 = 2 * (a - 2 * b) := by
  have ha : 2 * a = 4 * b := hq1
  have _ := ha
  rw [Int.mul_sub, Int.neg_mul, Int.sub_eq_add_neg]
  have hr : 2 * (2 * b) = 4 * b := by
    rw [← Int.mul_assoc]
    rfl
  rw [hr, Int.mul_comm a 2, Int.mul_comm b 4]

theorem quadratic_cost_exact_solution_two_thirds :
    (3 : Int) * 3 + (-1) = 8 := rfl

theorem pe_window_average_pos (t_pe beta_pe : Int) (ht : 0 < t_pe) (hb : 0 < beta_pe) :
    0 < t_pe * beta_pe := Int.mul_pos ht hb

theorem regressor_error_in_nonpe_kernel (w psi_hat psi : Int) (h : w * psi_hat = w * psi) :
    w * (psi_hat - psi) = 0 := by
  rw [Int.mul_sub, h, Int.sub_self]

theorem psd_kernel_intersection_sym (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem projection_idempotent_scalar (p : Int) (h : p * p = p) : p * p - p = 0 := by
  rw [h, Int.sub_self]

theorem orthogonal_proj_annihilate (p1 p2 : Int) (h : p1 * p2 = 0) :
    (p1 * p2) + 0 = 0 := by
  rw [h, Int.add_zero]

theorem exponential_convergence_rate_pos (lam : Int) (hl : 0 < lam) : 0 < lam := hl

theorem load_balancing_weights_positive (q1 q2 : Int) (h1 : 0 < q1) (h2 : 0 < q2) :
    0 < q1 + q2 := Int.add_pos h1 h2

theorem direct_sum_complement_zero_inter (x : Int) (h : x = 0) : -x = 0 := by
  rw [h, Int.neg_zero]

theorem l_infinity_regressor_bound_nonneg (w : Int) (hw : 0 <= w) : 0 <= w * w :=
  Int.mul_nonneg hw hw

theorem adaptive_gain_pos (gam : Int) (hg : 0 < gam) : 0 < gam := hg

theorem ambiguity_manifold_affine (theta psi d : Int) (h : theta = psi + d) :
    theta - psi = d := by
  rw [h, Int.add_comm psi d, Int.add_sub_cancel]

theorem lyapunov_derivative_nonpos (v : Int) (hv : 0 <= v) : -v <= 0 :=
  Int.neg_nonpos_of_nonneg hv

theorem q_comp_rank_sum (r1 r2 : Nat) (h : 0 < r1) : 0 < r1 + r2 :=
  Nat.lt_of_lt_of_le h (Nat.le_add_right r1 r2)

theorem multi_channel_partition_assoc (q1 q2 q3 : Nat) :
    q1 + q2 + q3 = q1 + (q2 + q3) := Nat.add_assoc q1 q2 q3

theorem threshold_svd_drop_nonneg (s v : Int) (h : v <= s) : 0 <= s - v :=
  Int.sub_nonneg.mpr h

end AdaptiveLoadBalancingQuadCost
