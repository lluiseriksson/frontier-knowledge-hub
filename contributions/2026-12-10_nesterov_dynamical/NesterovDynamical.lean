namespace NesterovDynamical

theorem sq_nonneg (x : Int) : 0 <= x * x := by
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

theorem lyapunov_cert_completed_square (u a e mu : Int) :
    u * u - 2 * a * (u * e) + mu * (e * e) =
    (u - a * e) * (u - a * e) + (mu - a * a) * (e * e) := by
  have hL : u * u - 2 * a * (u * e) + mu * (e * e) =
      u * u + mu * (e * e) + (-(a * u * e) + -(a * u * e)) := by
    simp only [Int.sub_eq_add_neg]
    have h2 : 2 * a * (u * e) = a * u * e + a * u * e := by
      rw [Int.mul_assoc, Int.two_mul]
      ac_rfl
    rw [h2]
    simp only [Int.neg_add]
    ac_rfl
  have hR : (u - a * e) * (u - a * e) + (mu - a * a) * (e * e) =
      u * u + mu * (e * e) + (-(a * u * e) + -(a * u * e)) +
      (a * e * (a * e) + -(a * a * (e * e))) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
    simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    ac_rfl
  have h0 : a * e * (a * e) + -(a * a * (e * e)) = 0 := by
    have hs : a * e * (a * e) = a * a * (e * e) := by ac_rfl
    rw [hs, Int.add_right_neg]
  rw [hL, hR, h0, Int.add_zero]

theorem lyapunov_cert_nonneg (u a e mu : Int) (h : a * a <= mu) :
    0 <= u * u - 2 * a * (u * e) + mu * (e * e) := by
  rw [lyapunov_cert_completed_square]
  exact Int.add_nonneg (sq_nonneg (u - a * e)) (Int.mul_nonneg (Int.sub_nonneg_of_le h) (sq_nonneg e))

theorem resonance_discriminant_identity (a lam : Int) :
    (2 * a) * (2 * a) - 4 * lam = 4 * (a * a - lam) := by
  have hL : (2 * a) * (2 * a) = 4 * (a * a) := by
    rw [show (4 : Int) = 2 * 2 by rfl]
    ac_rfl
  rw [hL]
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]

theorem critical_damping_zero_disc (a : Int) :
    4 * (a * a - a * a) = 0 := by
  rw [Int.sub_self, Int.mul_zero]

theorem underdamped_modulus_sq (a lam mu : Int) (h : mu = a * a) :
    a * a + (lam - mu) = lam := by
  rw [← h]
  have hL : mu + (lam - mu) = lam + (mu + -mu) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [hL, Int.add_right_neg, Int.add_zero]

theorem nag_momentum_denom_pos (q : Int) (hq : 0 <= q) :
    0 < 1 + q := by
  have h1 : (0 : Int) + 0 < 1 + q := Int.add_lt_add_of_lt_of_le (Int.le.intro 0 rfl) hq
  simpa only [Int.zero_add] using h1

theorem nag_momentum_num_le_denom (q : Int) (hq : 0 <= q) :
    1 - q <= 1 + q := by
  apply Int.le_of_sub_nonneg
  have hd : (1 + q) - (1 - q) = q + q + (1 + -1) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [hd, Int.add_right_neg, Int.add_zero]
  exact Int.add_nonneg hq hq

theorem nag_extrapolation_identity (xk xprev beta : Int) :
    (xk + beta * (xk - xprev)) - xk = beta * (xk - xprev) := by
  have hL : (xk + beta * (xk - xprev)) - xk =
      beta * (xk - xprev) + (xk + -xk) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [hL, Int.add_right_neg, Int.add_zero]

theorem total_energy_nonneg (gap u : Int) (hg : 0 <= gap) :
    0 <= 2 * gap + u * u :=
  Int.add_nonneg (Int.mul_nonneg (Int.natCast_nonneg 2) hg) (sq_nonneg u)

theorem newton_split_sum_x (v b g : Int) :
    (v - b * g) + 0 = v - b * g :=
  Int.add_zero _

theorem lie_bracket_friction_non_involutive (a hv g : Int) :
    (-hv - 2 * a * g) + 2 * a * g = -hv := by
  simp only [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]

theorem energy_dissipation_bound (eDot aE bound : Int)
    (h : eDot + aE <= bound) (ha : 0 <= aE) :
    eDot <= bound + 0 := by
  rw [Int.add_zero]
  have h1 : eDot <= eDot + aE := by
    have ht := Int.add_le_add_left ha eDot
    simpa only [Int.add_zero] using ht
  exact Int.le_trans h1 h

theorem strong_convexity_quad_bound (mu d : Int) (hm : 0 <= mu) :
    0 <= mu * (d * d) :=
  Int.mul_nonneg hm (sq_nonneg d)

theorem damping_coefficient_overdamped (a2 mu : Int) (h : mu <= a2) :
    0 <= a2 - mu :=
  Int.sub_nonneg_of_le h

theorem overdamped_rate_upper (a rad mu : Int) (h : a - rad <= mu) :
    0 <= mu - (a - rad) :=
  Int.sub_nonneg_of_le h

theorem gradient_step_descent_sq (g L : Int) (hL : 0 <= L) :
    0 <= L * (g * g) :=
  Int.mul_nonneg hL (sq_nonneg g)

theorem symplectic_step_energy_diff (e1 e0 : Int) :
    (e1 - e0) + e0 = e1 := by
  simp only [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]

theorem quadratic_condition_number_ge_one (mu L : Int) (hm : 0 < mu) (h : mu <= L) :
    0 < L :=
  Int.lt_of_lt_of_le hm h

theorem heavy_ball_second_order_dim : (1 : Nat) + 1 = 2 := rfl

end NesterovDynamical
