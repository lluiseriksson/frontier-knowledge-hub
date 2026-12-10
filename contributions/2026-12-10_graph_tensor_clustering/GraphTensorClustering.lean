namespace GraphTensorClustering

theorem laplacian_two_node_identity (w h0 h1 : Int) :
    w * (h0 - h1) * (h0 - h1) =
    (w * h0 * h0 + w * h1 * h1) - (w * h0 * h1 + w * h1 * h0) := by
  have hL : w * (h0 - h1) * (h0 - h1) =
      w * h0 * h0 + w * h1 * h1 + (-(w * h0 * h1) + -(w * h1 * h0)) := by
    simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul]
    simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    ac_rfl
  have hR : (w * h0 * h0 + w * h1 * h1) - (w * h0 * h1 + w * h1 * h0) =
      w * h0 * h0 + w * h1 * h1 + (-(w * h0 * h1) + -(w * h1 * h0)) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add]
  rw [hL, hR]

theorem dirichlet_term_nonneg (w d : Int) (hw : 0 <= w) :
    0 <= w * (d * d) := by
  have hd : 0 <= d * d := by
    match Int.le_total 0 d with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -d := by
        have ht := Int.add_le_add_right h (-d)
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have hs : (-d) * (-d) = d * d := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hs]
      exact Int.mul_nonneg hn hn
  exact Int.mul_nonneg hw hd

theorem frobenius_loss_nonneg (e1 e2 : Int) :
    0 <= e1 * e1 + e2 * e2 := by
  have hsq : ∀ x : Int, 0 <= x * x := by
    intro x
    match Int.le_total 0 x with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -x := by
        have ht := Int.add_le_add_right h (-x)
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have hs : (-x) * (-x) = x * x := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hs]
      exact Int.mul_nonneg hn hn
  exact Int.add_nonneg (hsq e1) (hsq e2)

theorem view_objective_monotone_beta (r1 reg1 r2 reg2 beta : Int)
    (hb : 0 <= beta) (hr : r1 <= r2) (hg : reg1 <= reg2) :
    r1 + beta * reg1 <= r2 + beta * reg2 :=
  Int.add_le_add hr (Int.mul_le_mul_of_nonneg_left hg hb)

theorem deep_factor_chain_assoc (z1 z2 z3 : Int) :
    (z1 * z2) * z3 = z1 * (z2 * z3) :=
  Int.mul_assoc z1 z2 z3

theorem monotone_update_descent_step (j0 j1 j2 : Int)
    (h1 : j1 <= j0) (h2 : j2 <= j1) :
    j2 <= j0 :=
  Int.le_trans h2 h1

theorem view_weight_simplex_balance (a1 a2 a3 : Int)
    (h : a1 + a2 + a3 = 1) (h1 : 0 <= a1) (h2 : 0 <= a2) :
    a3 <= 1 := by
  apply Int.le_of_sub_nonneg
  rw [← h]
  have hd : (a1 + a2 + a3) - a3 = (a1 + a2) + (a3 + -a3) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [hd, Int.add_right_neg, Int.add_zero]
  exact Int.add_nonneg h1 h2

theorem laplacian_degree_row_sum_zero (d w12 w13 : Int)
    (h : d = w12 + w13) :
    d - w12 - w13 = 0 := by
  rw [h]
  have hL : (w12 + w13) - w12 - w13 = (w12 + -w12) + (w13 + -w13) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [hL, Int.add_right_neg, Int.zero_add, Int.add_right_neg]

theorem symmetric_edge_weight_double (w d : Int) :
    w * d + w * d = 2 * (w * d) := by
  rw [Int.two_mul]

theorem zero_reg_beta_reduces_recon (r reg : Int) :
    r + 0 * reg = r := by
  rw [Int.zero_mul, Int.add_zero]

theorem cp_rank_one_outer_prod (b c a : Int) :
    (b * c) * a = b * (c * a) :=
  Int.mul_assoc b c a

theorem kkt_two_view_alpha_identity (e1 e2 : Int) :
    (e2 * e2) * e1 + (e1 * e1) * e2 = (e1 * e2) * (e1 + e2) := by
  simp only [Int.mul_add]
  ac_rfl

theorem harmonic_mean_dominates_unif_gap (e1 e2 : Int) :
    (e1 + e2) * (e1 + e2) - 4 * (e1 * e2) = (e1 - e2) * (e1 - e2) := by
  have h4 : 4 * (e1 * e2) = (e1 * e2 + e1 * e2) + (e1 * e2 + e1 * e2) := by
    rw [show (4 : Int) = 2 + 2 by rfl, Int.add_mul, Int.two_mul]
  have hL : (e1 + e2) * (e1 + e2) - 4 * (e1 * e2) =
      e1 * e1 + e2 * e2 + (-(e1 * e2) + -(e1 * e2)) +
      ((e1 * e2 + -(e1 * e2)) + (e1 * e2 + -(e1 * e2))) := by
    rw [h4]
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_add]
    ac_rfl
  have hR : (e1 - e2) * (e1 - e2) =
      e1 * e1 + e2 * e2 + (-(e1 * e2) + -(e1 * e2)) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
    simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    ac_rfl
  rw [hL, hR]
  simp only [Int.add_right_neg, Int.add_zero]

theorem sparse_graph_complexity_step (nnz M : Nat) (hM : 1 <= M) :
    nnz <= nnz * M := by
  have h1 := Nat.mul_le_mul_left nnz hM
  simpa only [Nat.mul_one] using h1

theorem multiview_sum_nonneg (v1 v2 : Int) (h1 : 0 <= v1) (h2 : 0 <= v2) :
    0 <= v1 + v2 :=
  Int.add_nonneg h1 h2

theorem unfolding_mode_perm_assoc (h k r : Nat) :
    (h * k) * r = h * (k * r) :=
  Nat.mul_assoc h k r

theorem nonnegative_factor_closed_mul (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a * b :=
  Int.mul_nonneg ha hb

theorem objective_difference_drop (oldVal newVal : Int) (h : newVal <= oldVal) :
    0 <= oldVal - newVal :=
  Int.sub_nonneg_of_le h

theorem gamma_gt_one_power_bound (gamma : Nat) (h : 2 <= gamma) :
    1 < gamma :=
  Nat.lt_of_lt_of_le (Nat.lt_succ_self 1) h

theorem two_view_weight_balance (w1 w2 : Int) (h : w1 + w2 = 1) :
    w2 = 1 - w1 := by
  have h1 : w2 = (w1 + w2) - w1 := by
    simp only [Int.sub_eq_add_neg]
    have hs : w1 + w2 + -w1 = w2 + (w1 + -w1) := by ac_rfl
    rw [hs, Int.add_right_neg, Int.add_zero]
  rw [h1, h]

end GraphTensorClustering
