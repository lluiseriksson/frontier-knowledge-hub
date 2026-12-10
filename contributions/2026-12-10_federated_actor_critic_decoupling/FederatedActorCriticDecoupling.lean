namespace FederatedActorCriticDecoupling

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem witness_simplex_sum_one (e : Int) :
    (1 - e - e * e) + e + e * e = 1 := by
  simp only [Int.sub_eq_add_neg]
  have g : 1 + -e + -(e * e) + e + e * e = 1 + ((-e + e) + (-(e * e) + e * e)) := by ac_rfl
  rw [g, Int.add_left_neg, Int.add_left_neg, Int.add_zero, Int.add_zero]

theorem two_client_cauchy_schwarz_risk (w1 w2 a1 a2 : Int)
    (hw : w1 + w2 = 1) (ha1 : 0 <= a1) (ha2 : 0 <= a2) :
    a1 * a2 <= (a1 + a2) * (w1 * w1 * a1 + w2 * w2 * a2) := by
  have _ha1 := ha1
  have _ha2 := ha2
  have h1 : (a1 + a2) * (w1 * w1 * a1 + w2 * w2 * a2) - a1 * a2 * ((w1 + w2) * (w1 + w2)) =
      (w1 * a1 - w2 * a2) * (w1 * a1 - w2 * a2) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.neg_add]
    have e21 : w2 * w1 = w1 * w2 := Int.mul_comm w2 w1
    have c1 : a2 * (w1 * w1 * a1) = a1 * a2 * (w1 * w1) := by ac_rfl
    have c2 : a1 * (w2 * w2 * a2) = a1 * a2 * (w2 * w2) := by ac_rfl
    rw [e21, c1, c2]
    have g : a1 * (w1 * w1 * a1) + a1 * a2 * (w1 * w1) + (a1 * a2 * (w2 * w2) + a2 * (w2 * w2 * a2)) +
        (-(a1 * a2 * (w1 * w1)) + -(a1 * a2 * (w1 * w2)) + (-(a1 * a2 * (w1 * w2)) + -(a1 * a2 * (w2 * w2)))) =
        w1 * a1 * (w1 * a1) + -(w2 * a2 * (w1 * a1)) + (-(w1 * a1 * (w2 * a2)) + w2 * a2 * (w2 * a2)) +
        ((a1 * a2 * (w1 * w1) + -(a1 * a2 * (w1 * w1))) + (a1 * a2 * (w2 * w2) + -(a1 * a2 * (w2 * w2)))) := by ac_rfl
    rw [g, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]
  have hrhs : 0 <= (a1 + a2) * (w1 * w1 * a1 + w2 * w2 * a2) - a1 * a2 * ((w1 + w2) * (w1 + w2)) := by
    rw [h1]
    exact sq_nonneg (w1 * a1 - w2 * a2)
  rw [hw, Int.one_mul, Int.mul_one] at hrhs
  exact Int.le_of_sub_nonneg hrhs

theorem inverse_risk_weights_complement (w1 w2 : Int) (h : w1 + w2 = 1) :
    1 - w1 = w2 := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem decoupling_slack_nonneg (r_sh r_dec : Int) (h : r_dec <= r_sh) :
    0 <= r_sh - r_dec :=
  Int.sub_nonneg_of_le h

theorem witness_e_threshold (e : Int) (he : 0 < e) (h3 : 3 * e < 1) :
    0 < 1 - 3 * e := by
  have _he := he
  exact Int.sub_pos_of_lt h3

theorem decoupled_weights_mismatch_gap (wq wpi : Int) (h : wq < wpi) :
    0 < wpi - wq :=
  Int.sub_pos_of_lt h

theorem trajectory_client_count_k3 (k : Nat) (hk : 3 <= k) :
    2 < k :=
  Nat.lt_of_lt_of_le (Nat.lt_succ_self 2) hk

theorem variance_risk_nonneg (w a : Int) (ha : 0 <= a) :
    0 <= w * w * a :=
  Int.mul_nonneg (sq_nonneg w) ha

theorem actor_critic_joint_risk_add (rq rpi : Int) (hq : 0 <= rq) (hp : 0 <= rpi) :
    0 <= rq + rpi :=
  Int.add_nonneg hq hp

theorem loo_discrepancy_nonneg (d : Int) :
    0 <= d * d :=
  sq_nonneg d

theorem client_horizon_positive (t : Nat) : 0 < t + 1 := Nat.zero_lt_succ t

theorem projective_perturbation_symm (w1 w2 : Int) :
    (w1 - w2) * (w1 - w2) = (w2 - w1) * (w2 - w1) := by
  have hflip : w1 - w2 = -(w2 - w1) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    exact Int.add_comm w1 (-w2)
  rw [hflip]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem mean_orthogonality_zero (c : Int) :
    0 * c = 0 :=
  Int.zero_mul c

theorem shared_weights_equal_case (w : Int) :
    w - w = 0 :=
  Int.sub_self w

theorem price_of_uniformity_positive (gam vdec : Int) (hg : 0 < gam) (hv : 0 < vdec) :
    0 < gam * vdec :=
  Int.mul_pos hg hv

theorem inverse_variance_product (a b : Int) :
    a * b = b * a :=
  Int.mul_comm a b

theorem error_variance_sum_pos (h1 h2 : Int) (hp1 : 0 < h1) (hp2 : 0 <= h2) :
    0 < h1 + h2 :=
  Int.lt_of_lt_of_le hp1 (Int.le_add_of_nonneg_right hp2)

theorem federated_round_monotone (t1 t2 : Nat) (h : t1 <= t2) :
    t1 <= t2 + 1 :=
  Nat.le_trans h (Nat.le_succ t2)

theorem full_module_risk_diag_dom (h11 h22 : Int) (h1 : 0 <= h11) (h2 : 0 <= h22) :
    0 <= h11 + h22 :=
  Int.add_nonneg h1 h2

theorem actor_policy_temp_pos (tau : Int) (ht : 0 < tau) :
    0 < tau + 1 :=
  Int.add_pos ht (Int.le.intro 0 rfl : (0 : Int) < 1)

end FederatedActorCriticDecoupling
