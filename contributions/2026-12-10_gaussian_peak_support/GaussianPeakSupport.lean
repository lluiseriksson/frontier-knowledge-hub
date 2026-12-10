namespace GaussianPeakSupport

theorem multiplicity_budget_strict_gap (n : Nat) :
    2 * n - 1 < 2 * n + 1 := by
  have h1 : 2 * n - 1 <= 2 * n := Nat.sub_le (2 * n) 1
  exact Nat.lt_of_le_of_lt h1 (Nat.lt_succ_self (2 * n))

theorem even_level_multiplicity_double (n : Nat) :
    2 * n = n + n :=
  Nat.two_mul n

theorem staircase_strict_chain (a1 a2 a3 : Int) (h1 : a1 < a2) (h2 : a2 < a3) :
    a1 < a3 :=
  Int.lt_trans h1 h2

theorem even_sign_test_nonpos (j0 c : Int) (h : j0 <= c) :
    j0 - c <= 0 :=
  Int.sub_nonpos_of_le h

theorem capacity_potential_vanishes (cap j_p : Int) (h : cap = j_p) :
    cap - j_p = 0 := by
  rw [h, Int.sub_self]

theorem peak_amplitude_nonneg (x amp : Int) (hx1 : -amp <= x) (hx2 : x <= amp) :
    0 <= 2 * amp := by
  have _h1 := hx1
  have _h2 := hx2
  exact Int.le_trans (Int.sub_nonneg_of_le (Int.le_trans hx1 hx2)) (by
    rw [Int.sub_eq_add_neg, Int.neg_neg, <- Int.two_mul amp]
    exact Int.le_refl (2 * amp))

theorem symmetric_atoms_first_moment_zero (p x : Int) :
    p * x + p * (-x) = 0 := by
  rw [Int.mul_neg, Int.add_right_neg]

theorem symmetric_atoms_second_moment (p x : Int) :
    p * (x * x) + p * ((-x) * (-x)) = 2 * (p * (x * x)) := by
  have hsq : (-x) * (-x) = x * x := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [hsq, <- Int.two_mul]

theorem discrete_mass_nonneg (p : Int) (hp : 0 <= p) :
    0 <= p + 0 := by
  rw [Int.add_zero]
  exact hp

theorem homotopy_endpoint_difference (kR kL pE : Int) :
    pE * kR - pE * kL = pE * (kR - kL) :=
  (Int.mul_sub pE kR kL).symm

theorem shifted_measure_support_interval (x amp : Int) (hx : x <= 2 * amp) :
    0 <= 2 * amp - x :=
  Int.sub_nonneg_of_le hx

theorem candidate_delta_residual (f : Int) (h : f = 1) :
    f - 1 = 0 := by
  rw [h, Int.sub_self]

theorem threshold_zero_base : (0 : Int) <= 0 := Int.le_refl 0

theorem two_point_binary_limit : (2 : Nat) * 2 - 1 = 3 := rfl

theorem hessian_nonneg_quadratic (q : Int) :
    0 <= q * q := by
  cases Int.le_total 0 q with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -q := Int.neg_nonneg_of_nonpos h
    have hm : (-q) * (-q) = q * q := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem interior_node_strict_bound (x a : Int) (hx : x < a) :
    0 < a - x :=
  Int.sub_pos_of_lt hx

theorem budget_odd_odd_parity (n : Nat) (hn : 1 <= n) :
    1 <= 2 * n - 1 := by
  have h2 : 2 <= 2 * n := by
    have hmul := Nat.mul_le_mul_left 2 hn
    rw [Nat.mul_one] at hmul
    exact hmul
  have hs := Nat.sub_le_sub_right h2 1
  exact hs

theorem support_cardinality_step (n : Nat) : n < n + 1 := Nat.lt_succ_self n

theorem capacity_monotone_interval (c1 c2 c3 : Int) (h1 : c1 <= c2) (h2 : c2 <= c3) :
    c1 <= c3 :=
  Int.le_trans h1 h2

theorem gaussian_channel_positive_snr (s n_var : Int) (hs : 0 < s) (hn : 0 < n_var) :
    0 < s * n_var :=
  Int.mul_pos hs hn

end GaussianPeakSupport
