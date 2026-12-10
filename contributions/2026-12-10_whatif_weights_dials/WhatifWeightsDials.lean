namespace WhatifWeightsDials

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem prior_plus_data_spd_diag (p0 x : Int) (hp : 0 < p0) :
    0 < p0 + x * x :=
  Int.lt_of_lt_of_le hp (Int.le_add_of_nonneg_right (sq_nonneg x))

theorem dial_weight_linear_combo (w0 c d : Int) (h : c = 0) :
    w0 + c * d = w0 := by
  rw [h, Int.zero_mul, Int.add_zero]

theorem map_objective_quadratic_excess (d1 d2 : Int) :
    0 <= 5 * (d1 * d1) + (d1 + d2) * (d1 + d2) + 3 * (d2 * d2) :=
  Int.add_nonneg
    (Int.add_nonneg (Int.mul_nonneg (Int.le.intro 5 rfl) (sq_nonneg d1)) (sq_nonneg (d1 + d2)))
    (Int.mul_nonneg (Int.le.intro 3 rfl) (sq_nonneg d2))

theorem precision_determinant_positive (a b c : Int) (h : b * b < a * c) :
    0 < a * c - b * b :=
  Int.sub_pos_of_lt h

theorem residual_norm_sq_nonneg (r1 r2 : Int) :
    0 <= r1 * r1 + r2 * r2 :=
  Int.add_nonneg (sq_nonneg r1) (sq_nonneg r2)

theorem dial_count_positive (k : Nat) : 0 < k + 1 := Nat.zero_lt_succ k

theorem trajectory_step_monotone (s1 s2 : Nat) (h : s1 <= s2) :
    s1 <= s2 + 1 :=
  Nat.le_trans h (Nat.le_succ s2)

theorem regularizer_beta_nonneg (beta c : Int) (hb : 0 <= beta) :
    0 <= beta * (c * c) :=
  Int.mul_nonneg hb (sq_nonneg c)

theorem temperature_tau_positive (tau : Int) (ht : 0 < tau) :
    0 <= tau :=
  Int.le_of_lt ht

theorem gauss_newton_gram_nonneg (a c : Int) :
    0 <= a * a + c * c :=
  Int.add_nonneg (sq_nonneg a) (sq_nonneg c)

theorem normal_equation_residual_zero (ax b : Int) (h : ax = b) :
    ax - b = 0 := by
  rw [h, Int.sub_self]

theorem control_cost_target_diff (y ystar : Int) (h : y = ystar) :
    y - ystar = 0 := by
  rw [h, Int.sub_self]

theorem world_model_latent_dim (z : Nat) (hz : 1 <= z) :
    0 < z :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hz

theorem frozen_backbone_delta_zero : (0 : Int) * 0 = 0 := rfl

theorem dial_composition_comm (c1 d1 c2 d2 : Int) :
    c1 * d1 + c2 * d2 = c2 * d2 + c1 * d1 :=
  Int.add_comm (c1 * d1) (c2 * d2)

theorem information_additivity (i1 i2 i3 : Int) :
    (i1 + i2) + i3 = i1 + (i2 + i3) :=
  Int.add_assoc i1 i2 i3

theorem calibration_subset_size (m n : Nat) (h : m <= n) :
    0 <= n - m := by
  have _h := h
  exact Nat.zero_le (n - m)

theorem precision_trace_positive (l1 l2 : Int) (h1 : 0 < l1) (h2 : 0 < l2) :
    0 < l1 + l2 :=
  Int.add_pos h1 h2

theorem map_uniqueness_gap (j jhat : Int) (h : jhat <= j) :
    0 <= j - jhat :=
  Int.sub_nonneg_of_le h

theorem linear_perturbation_assoc (w a b : Int) :
    (w + a) + b = w + (a + b) :=
  Int.add_assoc w a b

end WhatifWeightsDials
