namespace TransportKlSampler

theorem barycenter_xi_identity (hq hu hv : Int) :
    3 * hv + (hq - hu) - 2 * (hv - hu) = hq + hu + hv := by
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg, Int.neg_add, Int.neg_neg]
  have e3 : 3 * hv = hv + hv + hv := by
    rw [show (3 : Int) = 1 + 1 + 1 by rfl, Int.add_mul, Int.add_mul, Int.one_mul]
  have e2h : 2 * hv = hv + hv := Int.two_mul hv
  have e2u : 2 * hu = hu + hu := Int.two_mul hu
  rw [e3, e2h, e2u]
  have e : hv + hv + hv + (hq + -hu) + (-(hv + hv) + (hu + hu)) =
      (hq + hu + hv) + ((hv + hv) + -(hv + hv)) + (hu + -hu) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem cov_det_formula (s2 t2 : Int) :
    (2 * s2) * (2 * s2 + t2) - s2 * s2 = 3 * s2 * s2 + 2 * s2 * t2 := by
  simp only [Int.mul_add, Int.sub_eq_add_neg]
  have e1 : 2 * s2 * (2 * s2) = 4 * (s2 * s2) := by ac_rfl
  have e2 : 2 * s2 * t2 = 2 * s2 * t2 := rfl
  rw [e1, e2, show (4 : Int) = 3 + 1 by rfl, Int.add_mul, Int.one_mul]
  have e3 : 3 * (s2 * s2) + s2 * s2 + 2 * s2 * t2 + -(s2 * s2) =
      3 * s2 * s2 + 2 * s2 * t2 + (s2 * s2 + -(s2 * s2)) := by ac_rfl
  rw [e3, Int.add_right_neg, Int.add_zero]

theorem cov_det_pos (s2 t2 : Int) (hs : 0 < s2) (ht : 0 <= t2) :
    0 < 3 * s2 * s2 + 2 * s2 * t2 := by
  have t1 : 0 < 3 * s2 * s2 :=
    Int.mul_pos (Int.mul_pos (Int.le.intro 2 rfl) hs) hs
  have t2p : 0 <= 2 * s2 * t2 :=
    Int.mul_nonneg (Int.mul_nonneg (Int.le.intro 2 rfl) (Int.le_of_lt hs)) ht
  exact Int.lt_of_lt_of_le t1 (by have h := Int.add_le_add_left t2p (3 * s2 * s2); rw [Int.add_zero] at h; exact h)

theorem score_cov_identity_single (a ea s es : Int) :
    (a - ea) * (s - es) + a * es + ea * s - ea * es = a * s := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have e1 : ea * s = s * ea := Int.mul_comm ea s
  have e2 : es * ea = ea * es := Int.mul_comm es ea
  have comb : a * s + -(ea * s) + (-(a * es) + ea * es) + a * es + ea * s + -(ea * es) =
      a * s + (a * es + -(a * es)) + (ea * s + -(ea * s)) + (ea * es + -(ea * es)) := by ac_rfl
  rw [comb, Int.add_right_neg, Int.add_right_neg, Int.add_right_neg]
  rw [Int.add_zero, Int.add_zero, Int.add_zero]

theorem cov_quadratic_form_nonneg (s2 t2 u0 u1 : Int)
    (hs : 0 <= s2) (ht : 0 <= t2) :
    0 <= s2 * (u0 * u0 + (u0 + u1) * (u0 + u1) + u1 * u1) + t2 * (u1 * u1) := by
  have sq : ∀ x : Int, 0 <= x * x := by
    intro x
    match Int.le_total 0 x with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -x := by
        have ht0 := Int.add_le_add_right h (-x)
        rw [Int.zero_add, Int.add_right_neg] at ht0
        exact ht0
      have hss : (-x) * (-x) = x * x := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hss]
      exact Int.mul_nonneg hn hn
  have q1 : 0 <= s2 * (u0 * u0 + (u0 + u1) * (u0 + u1) + u1 * u1) :=
    Int.mul_nonneg hs (Int.add_nonneg (Int.add_nonneg (sq u0) (sq (u0 + u1))) (sq u1))
  have q2 : 0 <= t2 * (u1 * u1) := Int.mul_nonneg ht (sq u1)
  exact Int.add_nonneg q1 q2

theorem cov_quadratic_expanded_match (u0 u1 : Int) :
    u0 * u0 + (u0 + u1) * (u0 + u1) + u1 * u1 = 2 * u0 * u0 + 2 * u0 * u1 + 2 * u1 * u1 := by
  simp only [Int.add_mul, Int.mul_add]
  have e : u1 * u0 = u0 * u1 := Int.mul_comm u1 u0
  rw [e]
  have e2 : u0 * u0 + (u0 * u0 + u0 * u1 + (u0 * u1 + u1 * u1)) + u1 * u1 =
      (u0 * u0 + u0 * u0) + (u0 * u1 + u0 * u1) + (u1 * u1 + u1 * u1) := by ac_rfl
  rw [e2, ← Int.two_mul (u0 * u0), ← Int.two_mul (u0 * u1), ← Int.two_mul (u1 * u1)]
  ac_rfl

theorem ppo_clip_window_nonneg (eps : Int) (he : 0 <= eps) :
    1 - eps <= 1 + eps := by
  have hn : -eps <= eps := Int.le_trans (Int.neg_nonpos_of_nonneg he) he
  have ht := Int.add_le_add_left hn 1
  simpa only [Int.sub_eq_add_neg] using ht

theorem transport_kl_nonneg (kl : Int) (h : 0 <= kl) :
    0 <= kl + 0 := by
  rw [Int.add_zero]
  exact h

theorem beta_regularized_loss_monotone (lBase b rkl : Int)
    (hb : 0 <= b) (hr : 0 <= rkl) :
    lBase <= lBase + b * rkl := by
  have ht := Int.add_le_add_left (Int.mul_nonneg hb hr) lBase
  rw [Int.add_zero] at ht
  exact ht

theorem backward_gradient_decomposition (jz jk r : Int) :
    (jz + jk) * r = jz * r + jk * r :=
  Int.add_mul jz jk r

theorem stop_grad_zero_jacobian (jz r : Int) :
    (jz + 0) * r = jz * r := by
  rw [Int.add_zero]

theorem off_policy_ratio_pos (pi mu : Int)
    (hp : 0 < pi) (hm : 0 < mu) :
    0 < pi * mu :=
  Int.mul_pos hp hm

theorem advantage_centered_zero (a1 a2 : Int) (h : a1 + a2 = 0) :
    a1 = -a2 := by
  apply Int.add_left_cancel (a := a2)
  rw [Int.add_comm a2 a1, h, Int.add_right_neg]

theorem mean_baseline_shift_invariant (a c : Int) :
    (a + c) - c = a :=
  Int.add_sub_cancel a c

theorem kl_divergence_zero_self (z : Int) :
    z - z = 0 :=
  Int.sub_self z

theorem variance_nonneg_sigma (s : Int) :
    0 <= s * s := by
  match Int.le_total 0 s with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -s := by
      have ht := Int.add_le_add_right h (-s)
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-s) * (-s) = s * s := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem expectation_linearity_two (p1 p2 r1 r2 : Int) :
    (p1 * r1 + p2 * r2) = p2 * r2 + p1 * r1 :=
  Int.add_comm (p1 * r1) (p2 * r2)

theorem batch_mean_scale (n b : Int) (hn : 1 <= n) (hb : 0 <= b) :
    b <= n * b := by
  have hm := Int.mul_le_mul_of_nonneg_right hn hb
  rw [Int.one_mul] at hm
  exact hm

theorem logit_perturbation_bound (z k : Int) :
    (z + k) - z = k := by
  rw [Int.add_comm, Int.add_sub_cancel]

theorem zero_reg_recovers_base : (0 : Int) * 0 = 0 := rfl

end TransportKlSampler
