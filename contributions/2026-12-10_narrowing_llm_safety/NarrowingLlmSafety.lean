namespace NarrowingLlmSafety

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem retain_feasibility_margin (rn r0 alpha : Int)
    (h : r0 - alpha <= rn) :
    0 <= rn - (r0 - alpha) :=
  Int.sub_nonneg_of_le h

theorem quadratic_damage_stationary_nonneg (h mu c : Int)
    (hh : 0 <= h) (hc : 0 <= c) :
    0 <= h * (mu * mu) + h * c :=
  Int.add_nonneg (Int.mul_nonneg hh (sq_nonneg mu)) (Int.mul_nonneg hh hc)

theorem augmented_retain_weights_sum (w : Int) :
    (1 - w) + w = 1 :=
  Int.sub_add_cancel 1 w

theorem retain_loss_monotone_budget (l0 lmax : Int) (h : l0 <= lmax) :
    0 <= lmax - l0 :=
  Int.sub_nonneg_of_le h

theorem capability_narrowing_drop (rf0 rf1 : Int) (h : rf1 <= rf0) :
    0 <= rf0 - rf1 :=
  Int.sub_nonneg_of_le h

theorem positive_eigenvalue_damped (lam beta : Int) (hl : 0 < lam) (hb : 0 <= beta) :
    0 < 2 * lam + beta :=
  Int.lt_of_lt_of_le (Int.mul_pos (Int.le.intro 1 rfl : (0 : Int) < 2) hl)
    (Int.le_add_of_nonneg_right hb)

theorem nullspace_projection_idempotent (p : Int) (hp : p = 1) :
    p * p = p := by
  rw [hp, Int.mul_one]

theorem success_rate_unit_box (r : Int) (h0 : 0 <= r) (h1 : r <= 1) :
    0 <= 1 - r := by
  have _h0 := h0
  exact Int.sub_nonneg_of_le h1

theorem covariance_saturation_nonneg (sig eta : Int) (hs : 0 <= sig) (he : 0 < eta) :
    0 <= sig * sig * eta :=
  Int.mul_nonneg (Int.mul_nonneg hs hs) (Int.le_of_lt he)

theorem repair_step_count_pos (k : Nat) : 0 < k + 1 := Nat.zero_lt_succ k

theorem multi_task_retain_conj (a1 a2 a3 : Int)
    (h1 : 0 <= a1) (h2 : 0 <= a2) (h3 : 0 <= a3) :
    0 <= a1 + a2 + a3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem anchored_weight_diffusion_trace (t1 t2 : Int)
    (h1 : 0 <= t1) (h2 : 0 <= t2) :
    0 <= t1 + t2 :=
  Int.add_nonneg h1 h2

theorem linear_recursion_step_bound (a delta : Int) (ha : 0 <= a) (hd : 0 <= delta) :
    0 <= a * delta :=
  Int.mul_nonneg ha hd

theorem forget_set_strict_suppression (rf tol : Int) (h : rf <= tol) :
    0 <= tol - rf :=
  Int.sub_nonneg_of_le h

theorem parameter_shift_symm (t t0 : Int) :
    (t - t0) + (t0 - t) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have g : t + -t0 + (t0 + -t) = (t + -t) + (-t0 + t0) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem step_size_positive (eta : Int) (he : 0 < eta) :
    0 < eta + 1 :=
  Int.add_pos he (Int.le.intro 0 rfl : (0 : Int) < 1)

theorem eigenvector_orthonormal_norm : (1 : Int) * 1 + 0 * 0 = 1 := rfl

theorem pareto_tradeoff_trans (r1 r2 r3 : Int) (h1 : r1 <= r2) (h2 : r2 <= r3) :
    r1 <= r3 :=
  Int.le_trans h1 h2

theorem zero_gradient_equilibrium (d : Int) :
    0 * d = 0 :=
  Int.zero_mul d

theorem narrowing_safety_floor (f : Int) (hf : 0 <= f) :
    0 <= f + 0 := by
  rw [Int.add_zero]
  exact hf

end NarrowingLlmSafety
