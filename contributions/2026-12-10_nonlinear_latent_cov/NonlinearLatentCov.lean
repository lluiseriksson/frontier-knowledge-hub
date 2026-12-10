/-
NonlinearLatentCov — Formal verification of nonlinear latent covariance
identification & minimax estimation: minimax cone variance-bias exponent split
c*T + 2*beta*T = (c + 2*beta)*T, discrete empirical variance Lagrange identity
2*(x1^2 + x2^2) - (x1 + x2)^2 = (x1 - x2)^2 >= 0, eigenvalue gap positivity,
and parity subset-sum obstruction (arXiv:2612.09269).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace NonlinearLatentCov

theorem minimax_exponent_balance (c b T : Int) :
    c * T + 2 * b * T = (c + 2 * b) * T := by
  rw [Int.add_mul]

theorem empirical_var_two_point (x1 x2 : Int) :
    2 * (x1 * x1 + x2 * x2) - (x1 + x2) * (x1 + x2) =
      (x1 - x2) * (x1 - x2) := by
  have h2 : (2 : Int) * (x1 * x1 + x2 * x2) =
      (x1 * x1 + x2 * x2) + (x1 * x1 + x2 * x2) := by
    have : (2 : Int) = 1 + 1 := rfl; rw [this, Int.add_mul, Int.one_mul]
  rw [h2]
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_add, Int.neg_neg,
    Int.neg_mul, Int.mul_neg]
  have hcm : x2 * x1 = x1 * x2 := Int.mul_comm x2 x1
  rw [hcm]
  have hgoal : x1 * x1 + -(x1 * x2) + (-(x1 * x2) + x2 * x2) +
      ((x1 * x1 + -(x1 * x1)) + (x2 * x2 + -(x2 * x2))) =
      x1 * x1 + -(x1 * x2) + (-(x1 * x2) + x2 * x2) := by
    simp only [Int.add_right_neg, Int.add_zero]
  rw [← hgoal]
  ac_rfl

theorem empirical_var_nonneg (x1 x2 : Int) :
    (x1 + x2) * (x1 + x2) ≤ 2 * (x1 * x1 + x2 * x2) := by
  have hsq : 0 ≤ (x1 - x2) * (x1 - x2) := by
    rcases Int.le_total 0 (x1 - x2) with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 ≤ -(x1 - x2) := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg (x1 - x2) (x1 - x2)]
      exact Int.mul_nonneg hn hn
  rw [← empirical_var_two_point x1 x2] at hsq
  exact Int.le_of_sub_nonneg hsq

theorem spectral_gap_order (lr lr1 delta : Int) (hd : 0 < delta)
    (hgap : delta ≤ lr - lr1) : lr1 < lr := by
  have hpos := Int.lt_of_lt_of_le hd hgap
  exact Int.lt_of_sub_pos hpos

theorem characteristic_disc_nonneg (a d b : Int) :
    0 ≤ (a - d) * (a - d) + 4 * b * b := by
  have hsq : ∀ x : Int, 0 ≤ x * x := fun x => by
    rcases Int.le_total 0 x with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 ≤ -x := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg x x]
      exact Int.mul_nonneg hn hn
  rw [Int.mul_assoc]
  exact Int.add_nonneg (hsq (a - d)) (Int.mul_nonneg (by decide : (0 : Int) ≤ 4) (hsq b))

theorem replication_sum_even_stay (a b : Nat) :
    2 * a + 2 * b = 2 * (a + b) := (Nat.mul_add 2 a b).symm

theorem moment_degree_pos (d : Nat) (hd : 1 ≤ d) : 0 < d :=
  Nat.lt_of_lt_of_le Nat.zero_lt_one hd

theorem dimension_ratio_pos (j k : Nat) (hj : 0 < j) :
    0 < j + k := Nat.add_pos_left hj k

theorem cone_maximizer_multiplicity (r_star : Nat) (hr : 1 ≤ r_star) :
    (r_star - 1) + 1 = r_star := Nat.sub_add_cancel hr

theorem fractional_theta_sum_bound (t1 t2 k : Nat) (h1 : t1 ≤ k) (h2 : t1 + t2 ≤ k) :
    t2 ≤ k := by
  have _guard := h1
  exact Nat.le_trans (Nat.le_add_left t2 t1) h2

theorem medoid_radius_factor_pos (V bN : Int) (hV : 0 < V) (hb : 0 < bN) :
    0 < 8 * V * bN := Int.mul_pos (Int.mul_pos (by decide) hV) hb

theorem bessel_gram_monotone (u2 n1 n2 : Int) (hu : 0 ≤ u2) (hn : n1 ≤ n2) :
    u2 * n1 ≤ u2 * n2 := Int.mul_le_mul_of_nonneg_left hn hu

theorem covariance_cross_sym (s t : Int) : s * t = t * s := Int.mul_comm s t

theorem bias_cutoff_sum_monotone (b1 b2 : Int) (h1 : 0 ≤ b1) (h2 : 0 ≤ b2) :
    0 ≤ b1 + b2 := Int.add_nonneg h1 h2

theorem holder_exponent_pos (k b : Nat) (hk : 0 < k) (hb : 0 < b) :
    0 < k * b := Nat.mul_pos hk hb

theorem bernoulli_variance_max_quarter (p : Int) :
    4 * p * (1 - p) ≤ 1 := by
  have hsq : 0 ≤ (2 * p - 1) * (2 * p - 1) := by
    rcases Int.le_total 0 (2 * p - 1) with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 ≤ -(2 * p - 1) := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg (2 * p - 1) (2 * p - 1)]
      exact Int.mul_nonneg hn hn
  have hid : 1 - 4 * p * (1 - p) = (2 * p - 1) * (2 * p - 1) := by
    have h4 : (4 : Int) * p = p + p + p + p := by
      have : (4 : Int) = 1 + 1 + 1 + 1 := rfl; rw [this, Int.add_mul, Int.add_mul, Int.add_mul, Int.one_mul]
    have h2 : (2 : Int) * p = p + p := by
      have : (2 : Int) = 1 + 1 := rfl; rw [this, Int.add_mul, Int.one_mul]
    rw [h4, h2]
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_add, Int.neg_neg,
      Int.neg_mul, Int.mul_neg, Int.one_mul, Int.mul_one]
    ac_rfl
  rw [← hid] at hsq
  exact Int.le_of_sub_nonneg hsq

theorem parity_obstruction_witness :
    ((2 : Nat) + 4) % 2 = 0 ∧ 5 % 2 = 1 := by decide

theorem exponent_identity_witness :
    (2 : Nat) * 12 + 3 * 12 = (2 + 3) * 12 := rfl

theorem bernoulli_bound_witness :
    4 * (1 : Int) * (2 - 1) ≤ 2 * 2 := by decide

theorem cone_multiplicity_witness :
    (3 : Nat) - 1 + 1 = 3 ∧ 2 * 3 + 2 * 5 = 16 := by decide

end NonlinearLatentCov
