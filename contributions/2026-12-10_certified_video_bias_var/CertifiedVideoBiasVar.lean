namespace CertifiedVideoBiasVar

theorem symmetric_bias_variance_split (b x : Int) :
    (b + x) * (b + x) + (b - x) * (b - x) =
      2 * (b * b) + 2 * (x * x) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have e1 : x * b = b * x := Int.mul_comm x b
  rw [e1, Int.two_mul (b * b), Int.two_mul (x * x)]
  have e : b * b + b * x + (b * x + x * x) + (b * b + -(b * x) + (-(b * x) + x * x)) =
      b * b + b * b + (x * x + x * x) + ((b * x + -(b * x)) + (b * x + -(b * x))) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem nullspace_projector_1_2_idemp :
    (4 * 4 + (-2) * (-2) : Int) = 5 * 4 := rfl

theorem conformal_coverage_lower_cleared (n1 k aNum aDen : Int)
    (hk : aDen * (n1 + 1) - aNum * (n1 + 1) <= aDen * k) :
    0 <= aDen * k - (aDen * (n1 + 1) - aNum * (n1 + 1)) :=
  Int.sub_nonneg_of_le hk

theorem bias_fluctuation_lower_gap (b xi : Int) (hb : xi <= b) :
    0 <= b - xi :=
  Int.sub_nonneg_of_le hb

theorem regularization_mu_pos (mu : Int) (hm : 0 <= mu) :
    1 <= 1 + mu := by
  have ht := Int.add_le_add_left hm 1
  rw [Int.add_zero] at ht
  exact ht

theorem finite_sample_slack_denom (n1 : Int) (hn : 0 <= n1) :
    1 <= n1 + 1 := by
  have ht := Int.add_le_add_right hn 1
  rw [Int.zero_add] at ht
  exact ht

theorem pixel_variance_nonneg (v : Int) :
    0 <= v * v := by
  match Int.le_total 0 v with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -v := by
      have ht := Int.add_le_add_right h (-v)
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-v) * (-v) = v * v := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem calibrated_quantile_monotone (q1 q2 : Int) (h : q1 <= q2) :
    0 <= q2 - q1 :=
  Int.sub_nonneg_of_le h

theorem score_denominator_pos (u eta : Int) (hu : 0 <= u) (he : 1 <= eta) :
    0 < u + eta :=
  Int.lt_of_lt_of_le (Int.lt_of_lt_of_le (Int.le.intro 0 rfl) he) (by
    have ht := Int.add_le_add_right hu eta
    rw [Int.zero_add] at ht
    exact ht)

theorem selective_risk_upper (l eps : Int) (h : l <= eps) :
    l + 0 <= eps := by
  rw [Int.add_zero]
  exact h

theorem frame_pixel_count_pos (p t : Nat) (hp : 1 <= p) (ht : 1 <= t) :
    1 <= p * t :=
  Nat.mul_pos hp ht

theorem exchangeability_pair_swap (r1 r2 : Int) :
    r1 + r2 = r2 + r1 :=
  Int.add_comm r1 r2

theorem uncertainty_radius_nonneg (u : Int) (hu : 0 <= u) :
    0 <= u + 0 := by
  rw [Int.add_zero]
  exact hu

theorem frobenius_sq_add (b2 v2 : Int) (hb : 0 <= b2) (hv : 0 <= v2) :
    0 <= b2 + v2 :=
  Int.add_nonneg hb hv

theorem zero_mean_fluctuation_cancel (x : Int) :
    x + (-x) = 0 :=
  Int.add_right_neg x

theorem residual_tolerance_margin (err tol : Int) (h : tol < err) :
    0 < err - tol :=
  Int.sub_pos_of_lt h

theorem jacobian_trace_symm (t1 t2 : Int) (h : t1 = t2) :
    t1 - t2 = 0 := by
  rw [h, Int.sub_self]

theorem channel_bound_three : (3 : Nat) * 1 = 3 := rfl

theorem conformal_exact_two_percent : (1 : Nat) + 99 = 100 := rfl

theorem zero_bias_pure_variance : (0 : Int) * 0 = 0 := rfl

end CertifiedVideoBiasVar
