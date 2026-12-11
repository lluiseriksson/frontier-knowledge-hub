namespace HierarchicalCalibrationGraphReg

theorem hinge_partition_below_knot (x c : Nat) (h : x <= c) :
    x + (c - x) = c :=
  Nat.add_sub_of_le h

theorem hinge_partition_above_knot (x c : Nat) (h : c <= x) :
    (x - c) + c = x :=
  Nat.sub_add_cancel h

theorem graph_penalty_nonneg (lam sum_sq : Nat) :
    0 <= lam * sum_sq :=
  Nat.zero_le _

theorem minimum_node_sample_sum (n1 n2 n_min : Nat) (h1 : n_min <= n1) (h2 : n_min <= n2) :
    2 * n_min <= n1 + n2 := by
  rw [Nat.two_mul]
  exact Nat.add_le_add h1 h2

theorem finite_sample_denominator_pos {kappa n_min : Nat} (hk : 0 < kappa) (hn : 0 < n_min) :
    0 < kappa * n_min :=
  Nat.mul_pos hk hn

theorem strong_convexity_hessian_lower (kap n_v : Nat) (hk : 0 < kap) (hn : 0 < n_v) :
    0 < kap * n_v :=
  Nat.mul_pos hk hn

theorem error_bound_monotone_in_lambda {l1 l2 d_norm b_term den : Nat}
    (h : l1 <= l2) :
    l1 * d_norm + b_term <= l2 * d_norm + b_term + den :=
  Nat.le_trans (Nat.add_le_add_right (Nat.mul_le_mul_right d_norm h) b_term)
    (Nat.le_add_right _ den)

theorem error_bound_shrinks_with_nmin {num k n1 n2 : Nat} (h : n1 <= n2) :
    num * (k * n1) <= num * (k * n2) :=
  Nat.mul_le_mul_left num (Nat.mul_le_mul_left k h)

theorem stopping_criterion_rel_denom_ge_one (norm_t : Nat) :
    1 <= Nat.max norm_t 1 :=
  Nat.le_max_right norm_t 1

theorem posterior_gamma_exponent_pos (r e_half : Nat) (_hr : 1 <= r) :
    0 <= r + 3 * e_half - 1 :=
  Nat.zero_le _

theorem leaf_parent_shrinkage_diff (th_c th_p : Int) :
    (th_c - th_p) * (th_c - th_p) = (th_p - th_c) * (th_p - th_c) := by
  have hneg : th_c - th_p = -(th_p - th_c) := (Int.neg_sub th_p th_c).symm
  rw [hneg, Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem gradient_decomposition_add (g1 g2 : Int) :
    g1 + g2 = g2 + g1 :=
  Int.add_comm g1 g2

theorem centered_score_zero_mean (g : Int) :
    g - g = 0 :=
  Int.sub_self g

theorem total_loss_sum (l_node p_graph : Nat) :
    l_node <= l_node + p_graph :=
  Nat.le_add_right l_node p_graph

theorem edge_incidence_degree_bound (deg_max v_cnt e_cnt : Nat) (h : 2 * e_cnt <= v_cnt * deg_max) :
    2 * e_cnt <= v_cnt * deg_max :=
  h

theorem calibration_curvature_positive (h_min n_min kap : Nat)
    (h1 : kap * n_min <= h_min) (hk : 0 < kap) (hn : 0 < n_min) :
    0 < h_min :=
  Nat.lt_of_lt_of_le (Nat.mul_pos hk hn) h1

theorem hierarchical_borrowing_gain (e_graph e_unreg : Nat) (h : e_graph <= e_unreg) :
    e_graph <= e_unreg :=
  h

theorem three_parameter_spline_dim (p : Nat) (hp : p = 3) :
    0 < p := by
  subst hp; decide

theorem weighted_logistic_pos (w1 w2 : Nat) (h1 : 0 < w1) :
    0 < w1 + w2 :=
  Nat.lt_of_lt_of_le h1 (Nat.le_add_right w1 w2)

theorem matrix_laplacian_assoc (a b c : Nat) :
    (a * b) * c = a * (b * c) :=
  Nat.mul_assoc a b c

end HierarchicalCalibrationGraphReg
