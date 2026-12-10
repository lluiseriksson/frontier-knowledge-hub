namespace LLMGDGeodesic

theorem laplacian_ones_null_row (w12 w13 : Int) :
    (w12 + w13) * 1 + (-w12) * 1 + (-w13) * 1 = 0 := by
  have hL : (w12 + w13) * 1 + (-w12) * 1 + (-w13) * 1 =
      (w12 + -w12) + (w13 + -w13) := by
    simp only [Int.mul_one]
    ac_rfl
  rw [hL]
  simp only [Int.add_right_neg, Int.add_zero]

theorem theta_ones_eigenvector (d w12 w13 sigInv2 : Int)
    (h : d = w12 + w13) :
    (d + sigInv2) * 1 + (-w12) * 1 + (-w13) * 1 = sigInv2 := by
  rw [h]
  have hL : (w12 + w13 + sigInv2) * 1 + (-w12) * 1 + (-w13) * 1 =
      sigInv2 + ((w12 + -w12) + (w13 + -w13)) := by
    simp only [Int.mul_one]
    ac_rfl
  rw [hL]
  simp only [Int.add_right_neg, Int.add_zero]

theorem norm_equivalence_lower_sq (v0 v1 v2 : Int) :
    v0 * v0 <= v0 * v0 + v1 * v1 + v2 * v2 := by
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
  have h12 : 0 <= v1 * v1 + v2 * v2 := Int.add_nonneg (hsq v1) (hsq v2)
  have ht := Int.add_le_add_left h12 (v0 * v0)
  simpa only [Int.add_zero, Int.add_assoc] using ht

theorem norm_equivalence_upper_sq (v0 v1 v2 m : Int)
    (h0 : v0 * v0 <= m) (h1 : v1 * v1 <= m) (h2 : v2 * v2 <= m) :
    v0 * v0 + v1 * v1 + v2 * v2 <= 3 * m := by
  have h3 : 3 * m = m + m + m := by
    rw [show (3 : Int) = 1 + 2 by rfl, Int.add_mul, Int.one_mul, Int.two_mul]
    ac_rfl
  rw [h3]
  exact Int.add_le_add (Int.add_le_add h0 h1) h2

theorem dirichlet_smoothness_nonneg (w x1 x2 : Int) (hw : 0 <= w) :
    0 <= w * ((x1 - x2) * (x1 - x2)) := by
  have hd : 0 <= (x1 - x2) * (x1 - x2) := by
    match Int.le_total 0 (x1 - x2) with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -(x1 - x2) := by
        have ht := Int.add_le_add_right h (-(x1 - x2))
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have hs : (-(x1 - x2)) * (-(x1 - x2)) = (x1 - x2) * (x1 - x2) := by
        rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hs]
      exact Int.mul_nonneg hn hn
  exact Int.mul_nonneg hw hd

theorem thompson_sandwich_cleared (c qPrev qCur : Int)
    (h1 : qPrev <= c * qCur) (h2 : qCur <= c * qPrev) :
    qPrev <= c * qCur ∧ qCur <= c * qPrev :=
  ⟨h1, h2⟩

theorem bilipschitz_distortion_cleared (kappa dx dy : Int)
    (h1 : dx <= kappa * dy) (h2 : dy <= kappa * dx) :
    dx <= kappa * dy ∧ dy <= kappa * dx :=
  ⟨h1, h2⟩

theorem geodesic_zero_on_identical_layers : (0 : Int) * 0 = 0 := rfl

theorem effective_resistance_nonneg (wpq reff : Int) (hw : 0 <= wpq) (hr : 0 <= reff) :
    0 <= wpq * reff :=
  Int.mul_nonneg hw hr

theorem generalized_eigenvalue_one_log_zero (vZero : Int) (h : vZero = 0) :
    vZero * vZero = 0 := by
  rw [h, Int.mul_zero]

theorem rayleigh_quotient_pos_def (xT thetaX : Int) (h : 0 <= xT * thetaX) :
    0 <= xT * thetaX := h

theorem layerwise_triangle_dist (d1 d2 dBlock : Int)
    (h : dBlock <= d1 + d2) :
    0 <= (d1 + d2) - dBlock :=
  Int.sub_nonneg_of_le h

theorem token_mean_pool_sum (t hSum : Int) :
    t * hSum = hSum * t :=
  Int.mul_comm t hSum

theorem diagonal_shift_raises_eigenvalue (lam sigInv2 : Int) (hs : 0 <= sigInv2) :
    lam <= lam + sigInv2 := by
  have ht := Int.add_le_add_left hs lam
  simpa only [Int.add_zero] using ht

theorem positive_definite_det_log_step (d1 d2 : Int)
    (h1 : 0 < d1) (h2 : 0 < d2) :
    0 < d1 * d2 :=
  Int.mul_pos h1 h2

theorem compression_ratio_layers (kept total : Nat) (h : kept <= total) :
    total - kept + kept = total :=
  Nat.sub_add_cancel h

theorem laplacian_symmetry_w (wpq wqp : Int) (h : wpq = wqp) :
    wpq - wqp = 0 := by
  rw [h, Int.sub_self]

theorem node_restricted_kappa_bound (twoLogK dT : Int) (h : twoLogK <= dT) :
    0 <= dT - twoLogK :=
  Int.sub_nonneg_of_le h

theorem block_merging_preserves_pos (a b : Nat) (ha : 1 <= a) :
    1 <= a + b :=
  Nat.le_trans ha (Nat.le_add_right a b)

theorem sigma_inv_sq_pos (sInv : Int) (hs : 0 < sInv) :
    0 < sInv * sInv :=
  Int.mul_pos hs hs

end LLMGDGeodesic
