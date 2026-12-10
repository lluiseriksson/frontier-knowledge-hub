namespace GraphCollabPropagator

theorem symmetrized_measurement_trace_two (p1 p2 x1 x2 t11 t12 t22 : Int) :
    2 * (p1 * (t11 * x1 + t12 * x2) + p2 * (t12 * x1 + t22 * x2)) =
    (p1 * x1 + x1 * p1) * t11 + (p1 * x2 + x1 * p2) * t12 +
    (p2 * x1 + x2 * p1) * t12 + (p2 * x2 + x2 * p2) * t22 := by
  rw [Int.two_mul]
  simp only [Int.add_mul, Int.mul_add]
  ac_rfl

theorem margin_prior_identity (d sig2 pu pi pj : Int) :
    pu * (d * sig2 * (pi - pj)) = d * sig2 * (pu * (pi - pj)) := by
  ac_rfl

theorem row_pressure_sq_nonneg (pa xk xa pk : Int) :
    0 <= (pa * xk + xa * pk) * (pa * xk + xa * pk) := by
  match Int.le_total 0 (pa * xk + xa * pk) with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -(pa * xk + xa * pk) := by
      have ht := Int.add_le_add_right h (-(pa * xk + xa * pk))
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-(pa * xk + xa * pk)) * (-(pa * xk + xa * pk)) =
        (pa * xk + xa * pk) * (pa * xk + xa * pk) := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem psd_trace_nonneg_from_z (z11 z12 z21 z22 : Int) :
    0 <= (z11 * z11 + z12 * z12) + (z21 * z21 + z22 * z22) := by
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
  exact Int.add_nonneg (Int.add_nonneg (hsq z11) (hsq z12)) (Int.add_nonneg (hsq z21) (hsq z22))

theorem propagator_embedding_assoc (P Z x : Int) :
    (P * Z) * x = P * (Z * x) :=
  Int.mul_assoc P Z x

theorem regularized_objective_monotone (loss1 tr1 loss2 tr2 lam : Int)
    (hl : 0 <= lam) (h1 : loss1 <= loss2) (h2 : tr1 <= tr2) :
    loss1 + lam * tr1 <= loss2 + lam * tr2 :=
  Int.add_le_add h1 (Int.mul_le_mul_of_nonneg_left h2 hl)

theorem prelearning_positive_alignment (d sig2 gap : Int)
    (hd : 0 <= d) (hs : 0 <= sig2) (hg : 0 <= gap) :
    0 <= d * sig2 * gap :=
  Int.mul_nonneg (Int.mul_nonneg hd hs) hg

theorem triplet_pos_neg_swap_antisym (pu pi pj : Int) :
    pu * (pi - pj) + pu * (pj - pi) = 0 := by
  have hL : pu * (pi - pj) + pu * (pj - pi) =
      (pu * pi + -(pu * pi)) + (pu * pj + -(pu * pj)) := by
    simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]
    ac_rfl
  rw [hL]
  simp only [Int.add_right_neg, Int.add_zero]

theorem symmetric_matrix_transpose_entry (c12 c21 : Int) (h : c12 = c21) :
    c12 - c21 = 0 := by
  rw [h, Int.sub_self]

theorem ctau_diagonal_entry (p x : Int) :
    p * x + x * p = 2 * (p * x) := by
  rw [Int.mul_comm x p, Int.two_mul]

theorem equip_sampler_prob_positive (w t : Int) (hw : 0 <= w) (ht : 0 <= t) :
    0 <= w * t :=
  Int.mul_nonneg hw ht

theorem rank_bound_factor_dim (n d : Nat) (h : d <= n) :
    d <= n := h

theorem trace_norm_additivity (tA tB : Int) (ha : 0 <= tA) (hb : 0 <= tB) :
    0 <= tA + tB :=
  Int.add_nonneg ha hb

theorem margin_shift_translation (m1 m2 delta : Int) (h : m1 <= m2) :
    m1 + delta <= m2 + delta :=
  Int.add_le_add_right h delta

theorem variance_scale_linear (d s2 : Int) (hd : 0 <= d) (hs : 0 <= s2) :
    0 <= d * s2 :=
  Int.mul_nonneg hd hs

theorem gradient_norm_sum_two (g1 g2 : Int) (h1 : 0 <= g1) (h2 : 0 <= g2) :
    0 <= g1 + g2 :=
  Int.add_nonneg h1 h2

theorem outer_product_rank_one_trace (z1 z2 : Int) :
    z1 * z1 + z2 * z2 = z2 * z2 + z1 * z1 :=
  Int.add_comm _ _

theorem positive_margin_threshold (m t : Int) (h : t < m) :
    0 < m - t :=
  Int.sub_pos_of_lt h

theorem triplet_count_scale (T : Nat) (hT : 1 <= T) :
    0 < T := hT

theorem loss_derivative_weight_nonneg (l2 g : Int) (hg : 0 <= g) :
    0 <= (l2 * l2) * g := by
  have hl : 0 <= l2 * l2 := by
    match Int.le_total 0 l2 with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -l2 := by
        have ht := Int.add_le_add_right h (-l2)
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have hs : (-l2) * (-l2) = l2 * l2 := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hs]
      exact Int.mul_nonneg hn hn
  exact Int.mul_nonneg hl hg

end GraphCollabPropagator
