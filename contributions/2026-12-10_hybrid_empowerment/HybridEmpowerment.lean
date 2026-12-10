namespace HybridEmpowerment

theorem mutual_info_nonneg_from_cond (hTot hCond : Int) (h : hCond <= hTot) :
    0 <= hTot - hCond :=
  Int.sub_nonneg_of_le h

theorem mutual_info_entropy_identity (hTot hCond iVal : Int)
    (h : iVal = hTot - hCond) :
    iVal + hCond = hTot := by
  rw [h]
  simp only [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]

theorem ltv_one_step_shift (a0 x0 b0 u0 du : Int) :
    (a0 * x0 + b0 * (u0 + du)) - (a0 * x0 + b0 * u0) = b0 * du := by
  have hL : (a0 * x0 + b0 * (u0 + du)) - (a0 * x0 + b0 * u0) =
      b0 * du + ((a0 * x0 + -(a0 * x0)) + (b0 * u0 + -(b0 * u0))) := by
    simp only [Int.sub_eq_add_neg, Int.mul_add]
    simp only [Int.neg_add]
    ac_rfl
  rw [hL]
  simp only [Int.add_right_neg, Int.add_zero]

theorem ltv_two_step_prop (a1 a0 x0 b0 u0 du b1 u1 : Int) :
    (a1 * (a0 * x0 + b0 * (u0 + du)) + b1 * u1) -
    (a1 * (a0 * x0 + b0 * u0) + b1 * u1) =
    (a1 * b0) * du := by
  have hL : (a1 * (a0 * x0 + b0 * (u0 + du)) + b1 * u1) -
      (a1 * (a0 * x0 + b0 * u0) + b1 * u1) =
      (a1 * b0) * du + ((a1 * (a0 * x0) + -(a1 * (a0 * x0))) +
        (a1 * (b0 * u0) + -(a1 * (b0 * u0))) + (b1 * u1 + -(b1 * u1))) := by
    simp only [Int.sub_eq_add_neg, Int.mul_add]
    simp only [Int.neg_add]
    ac_rfl
  rw [hL]
  simp only [Int.add_right_neg, Int.add_zero]

theorem saltation_matrix_assoc (p211 p212 p221 p222 s11 s21 p1 : Int) :
    p211 * (s11 * p1) + p212 * (s21 * p1) + (p221 * 0 + p222 * 0) =
    (p211 * s11 + p212 * s21) * p1 := by
  simp only [Int.mul_zero, Int.add_zero, Int.add_mul]
  ac_rfl

theorem det_two_by_two_prod_diag (d1 d2 : Int) :
    (d1 * d2) * 1 = d1 * d2 :=
  Int.mul_one _

theorem waterfilling_kkt_level (p1 n1 p2 n2 nu : Int)
    (h1 : p1 + n1 = nu) (h2 : p2 + n2 = nu) :
    p1 + n1 = p2 + n2 := by
  rw [h1, h2]

theorem waterfilling_total_power_balance (p1 p2 p3 n1 n2 n3 nu : Int)
    (h1 : p1 + n1 = nu) (h2 : p2 + n2 = nu) (h3 : p3 + n3 = nu) :
    (p1 + p2 + p3) + (n1 + n2 + n3) = 3 * nu := by
  have h3nu : 3 * nu = nu + nu + nu := by
    rw [show (3 : Int) = 1 + 2 by rfl, Int.add_mul, Int.one_mul, Int.two_mul]
    ac_rfl
  have hL : (p1 + p2 + p3) + (n1 + n2 + n3) =
      (p1 + n1) + (p2 + n2) + (p3 + n3) := by ac_rfl
  rw [hL, h1, h2, h3, h3nu]

theorem waterfilling_equal_marginal_gain (sv sig2 P nu : Int)
    (h : P * sv + sig2 = nu * sv) :
    sv * nu = (sig2 + sv * P) := by
  have hs : sig2 + sv * P = P * sv + sig2 := by ac_rfl
  rw [hs, h]
  ac_rfl

theorem channel_capacity_monotone_power (s2 P1 P2 : Int)
    (hs : 0 <= s2) (hp : P1 <= P2) :
    s2 * P1 <= s2 * P2 :=
  Int.mul_le_mul_of_nonneg_left hp hs

theorem noise_variance_scaling (sig x : Int) (hs : 0 <= sig) :
    0 <= sig * sig * (x * x) := by
  have hx : 0 <= x * x := by
    match Int.le_total 0 x with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -x := by
        have ht := Int.add_le_add_right h (-x)
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have hs2 : (-x) * (-x) = x * x := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hs2]
      exact Int.mul_nonneg hn hn
  exact Int.mul_nonneg (Int.mul_nonneg hs hs) hx

theorem hybrid_k_transitions_ordered (t0 tau1 tauK T : Nat)
    (h1 : t0 < tau1) (h2 : tau1 <= tauK) (h3 : tauK < T) :
    t0 < T :=
  Nat.lt_trans (Nat.lt_of_lt_of_le h1 h2) h3

theorem control_horizon_step_count (N : Nat) (hN : 1 <= N) :
    (N - 1) + 1 = N :=
  Nat.sub_add_cancel hN

theorem sensitivity_col_count_eq_horizon (N m : Nat) :
    N * m = m * N :=
  Nat.mul_comm N m

theorem saltation_identity_neutral (a11 a12 a21 a22 : Int) :
    1 * a11 + 0 * a21 = a11 ∧ 1 * a12 + 0 * a22 = a12 := by
  rw [Int.one_mul, Int.zero_mul, Int.add_zero, Int.one_mul, Int.zero_mul, Int.add_zero]
  exact ⟨rfl, rfl⟩

theorem gramian_gram_diag_nonneg (s1 s2 : Int)
    (h1 : 0 <= s1) (h2 : 0 <= s2) :
    0 <= s1 * s1 + s2 * s2 :=
  Int.add_nonneg (Int.mul_nonneg h1 h1) (Int.mul_nonneg h2 h2)

theorem feedback_vs_openloop_emp_bound (eOL eFB : Int) (h : eOL <= eFB) :
    0 <= eFB - eOL :=
  Int.sub_nonneg_of_le h

theorem discrete_markov_horizon_add (n1 n2 : Nat) :
    n1 + n2 = n2 + n1 :=
  Nat.add_comm n1 n2

theorem zero_power_mode_snr_zero (sv sig2 : Int) :
    sig2 + sv * 0 = sig2 := by
  rw [Int.mul_zero, Int.add_zero]

theorem empowerment_nonneg (mi : Int) (h : 0 <= mi) :
    0 <= mi := h

end HybridEmpowerment
