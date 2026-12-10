namespace HeatConductionEntropy

theorem noneq_entropy_below_eq (sEq quad twoRho : Int)
    (hq : 0 <= quad) (hr : 0 < twoRho) :
    sEq * twoRho - quad <= sEq * twoRho := by
  have _gr := hr
  have ht := Int.add_le_add_left (Int.neg_nonpos_of_nonneg hq) (sEq * twoRho)
  rw [Int.add_zero] at ht
  simpa only [Int.sub_eq_add_neg] using ht

theorem onsager_entropy_production_nonneg (l00 l11 l22 x0 x1 x2 : Int)
    (h0 : 0 <= l00) (h1 : 0 <= l11) (h2 : 0 <= l22) :
    0 <= l00 * (x0 * x0) + l11 * (x1 * x1) + l22 * (x2 * x2) := by
  have sq : ∀ x : Int, 0 <= x * x := by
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
  exact Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg h0 (sq x0)) (Int.mul_nonneg h1 (sq x1)))
    (Int.mul_nonneg h2 (sq x2))

theorem flux_product_rule_split (y db dy b : Int) :
    (y * db + b * dy) - y * db = b * dy := by
  rw [Int.add_comm (y * db) (b * dy), Int.add_sub_cancel]

theorem heat_flux_channel_split (l1 dBeta qY : Int) :
    l1 * dBeta + qY = qY + l1 * dBeta :=
  Int.add_comm (l1 * dBeta) qY

theorem fourier_law_sign_match (k dT : Int)
    (hk : 0 <= k) (hd : 0 <= dT) :
    -(k * dT) <= 0 := by
  have hp := Int.mul_nonneg hk hd
  exact Int.neg_nonpos_of_nonneg hp

theorem steady_energy_balance_zero (rhoEdot divQ : Int)
    (h : rhoEdot + divQ = 0) (hdiv : divQ = 0) :
    rhoEdot = 0 := by
  rw [hdiv, Int.add_zero] at h
  exact h

theorem second_law_sigma_ge_zero (rhoSdot divJ sigma : Int)
    (h1 : rhoSdot + divJ = sigma) (hs : 0 <= sigma) :
    0 <= rhoSdot + divJ := by
  rw [h1]
  exact hs

theorem internal_var_stiffness_det_pos (m00 m11 m01 : Int)
    (h : m01 * m01 < m00 * m11) :
    0 < m00 * m11 - m01 * m01 :=
  Int.sub_pos_of_lt h

theorem specific_heat_pos (rho cv : Int)
    (hr : 0 < rho) (hc : 0 < cv) :
    0 < rho * cv :=
  Int.mul_pos hr hc

theorem reciprocal_temp_ordering (t1 t2 : Int)
    (h1 : 0 < t1) (hle : t1 <= t2) :
    0 < t2 :=
  Int.lt_of_lt_of_le h1 hle

theorem onsager_symmetry_exchange (l12 l21 : Int) (h : l12 = l21) :
    l12 - l21 = 0 := by
  rw [h, Int.sub_self]

theorem current_entropy_flux_add (qT by0 BY : Int) :
    (qT + by0) + BY = qT + (by0 + BY) :=
  Int.add_assoc qT by0 BY

theorem cattaneo_vernotte_relaxation (tau q qEq : Int)
    (ht : 0 <= tau) (hq : qEq <= q) :
    0 <= tau * (q - qEq) :=
  Int.mul_nonneg ht (Int.sub_nonneg_of_le hq)

theorem ballistic_hyperbolic_speed_sq (c : Int) :
    0 <= c * c := by
  match Int.le_total 0 c with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -c := by
      have ht := Int.add_le_add_right h (-c)
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-c) * (-c) = c * c := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem guyer_krumhansl_damping (l2 q : Int) (hl : 0 <= l2) (hq : 0 <= q) :
    0 <= l2 * q :=
  Int.mul_nonneg hl hq

theorem equilibrium_zero_internal_vars (sEq : Int) :
    sEq - 0 = sEq :=
  Int.sub_zero sEq

theorem tensor_trace_symmetry (y11 y22 : Int) :
    y11 + y22 = y22 + y11 :=
  Int.add_comm y11 y22

theorem adiabatic_wall_zero_flux (q : Int) (h : q = 0) :
    q * q = 0 := by
  rw [h, Int.mul_zero]

theorem reversible_entropy_production_null (s : Int) (h : s = 0) :
    s + 0 = 0 := by
  rw [h]
  rfl

theorem unit_density_capacity : (1 : Int) * 1 = 1 := rfl

end HeatConductionEntropy
