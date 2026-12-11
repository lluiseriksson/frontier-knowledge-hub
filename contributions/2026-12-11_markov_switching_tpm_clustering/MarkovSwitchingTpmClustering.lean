namespace MarkovSwitchingTpmClustering

theorem tpm_row_stochastic_sum_one (p1 p2 : Int) (h : p1 + p2 = 1) :
    1 - (p1 + p2) = 0 := by
  rw [h, Int.sub_self]

theorem frobenius_sq_zero_identical (p : Int) :
    (p - p) * (p - p) = 0 := by
  rw [Int.sub_self]
  rfl

theorem frobenius_sq_nonneg (a b : Int) :
    0 <= (a - b) * (a - b) :=
  match Int.le_total 0 (a - b) with
  | Or.inl h => Int.mul_nonneg h h
  | Or.inr h => by
    rw [← Int.neg_mul_neg (a - b) (a - b)]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem hamming_step_triangle (d12 d23 d13 : Nat) (h : d13 <= d12 + d23) :
    d13 <= d12 + d23 + 0 := by
  rw [Nat.add_zero]
  exact h

theorem hamming_dist_bounded_by_length (d len : Nat) (h : d <= len) :
    d <= len + 0 := by
  rw [Nat.add_zero]
  exact h

theorem cluster_parsimony_reduces_params (g k dof : Int) (hg : g < k) (hd : 0 < dof) :
    g * dof < k * dof :=
  Int.mul_lt_mul_of_pos_right hg hd

theorem cluster_param_dof_2x2 : (2 : Nat) * (2 - 1) = 2 := rfl

theorem cluster_param_dof_3x3 : (3 : Nat) * (3 - 1) = 6 := rfl

theorem sample_param_saving_24 : (36 : Nat) - 12 = 24 := rfl

theorem ms_ar_lag_count_pos (p : Nat) : 0 < p + 1 := Nat.succ_pos p

theorem regime_count_at_least_two (j : Nat) (hj : 2 <= j) : 0 < j :=
  Nat.lt_of_lt_of_le (Nat.succ_pos 1) hj

theorem wald_statistic_nonneg (w : Int) (hw : 0 <= w) : 0 <= w + 0 := by
  rw [Int.add_zero]
  exact hw

theorem likelihood_ratio_improvement (l_alt l_null : Int) (h : l_null <= l_alt) :
    0 <= l_alt - l_null :=
  Int.sub_nonneg.mpr h

theorem two_phase_cluster_bounds (g k : Nat) (h1 : 1 <= g) (h2 : g <= k) :
    1 <= k :=
  Nat.le_trans h1 h2

theorem gaussian_innovation_variance_pos (sig2 : Int) (hs : 0 < sig2) :
    0 < 2 * sig2 :=
  Int.mul_pos (by decide) hs

theorem treasury_bond_stock_blocks (n1 n2 : Nat) : n1 + n2 = n2 + n1 := Nat.add_comm n1 n2

theorem independent_chain_upper_bound (k : Nat) : k <= k + 1 := Nat.le_succ k

theorem sample_frob_dist_one_fifth : (9 : Nat) + 1 + 1 + 9 = 20 := rfl

theorem hamming_symmetry_point (a b : Nat) (h : a = b) : a - b = 0 := by
  rw [h, Nat.sub_self]

theorem markov_property_one_step (t : Nat) : t < t + 1 := Nat.lt_succ_self t

end MarkovSwitchingTpmClustering
