namespace IsotropicTrispectrumEstimator

theorem momentum_conservation_change_of_vars (k1 k2 k3 : Int) :
    (-(k1 + k2 + k3)) + k3 + k2 + k1 = 0 := by
  have har : (-(k1 + k2 + k3)) + k3 + k2 + k1 =
      (k1 + k2 + k3) + -(k1 + k2 + k3) := by ac_rfl
  rw [har, ← Int.sub_eq_add_neg, Int.sub_self]

theorem filtered_cubic_momentum_recovery (p q k : Int) :
    p + (q - p) + (k - q) = k := by
  repeat rw [Int.sub_eq_add_neg]
  have zp : p + -p = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have zq : q + -q = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (p + (q + -p)) + (k + -q) = k + ((p + -p) + (q + -q)) := by ac_rfl
  rw [har, zp, zq, Int.add_zero, Int.add_zero]

theorem wigner3j_triangle_sums_nonneg (l1 l2 l3 : Int)
    (h1 : l3 <= l1 + l2) (h2 : l1 <= l2 + l3) (h3 : l2 <= l1 + l3) :
    0 <= l1 + l2 - l3 ∧ 0 <= l2 + l3 - l1 ∧ 0 <= l1 + l3 - l2 :=
  And.intro (Int.sub_nonneg.mpr h1) (And.intro (Int.sub_nonneg.mpr h2) (Int.sub_nonneg.mpr h3))

theorem isotropic_parity_phase_sq (s : Int) (h : s * s = 1) :
    (s * s) * (s * s) = 1 := by rw [h, Int.one_mul]

theorem kurt_spectrum_31_and_22_deg : (3 : Nat) + 1 = 2 + 2 := rfl

theorem convolution_sum_factorization_2 (a1 a2 b1 b2 : Int) :
    (a1 + a2) * (b1 + b2) = a1 * b1 + a1 * b2 + (a2 * b1 + a2 * b2) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add]

theorem power_spectrum_pos_scales_inv_weight (p1 p2 w : Int) (hp : p1 < p2) (hw : 0 < w) :
    w * p1 < w * p2 := by
  have hsub : w * p2 - w * p1 = w * (p2 - p1) := (Int.mul_sub w p2 p1).symm
  exact Int.sub_pos.mp (by rw [hsub]; exact Int.mul_pos hw (Int.sub_pos.mpr hp))

theorem connected_four_point_symm_swap (d1 d2 d3 d4 : Int) :
    (d1 * d2) * (d3 * d4) = (d4 * d3) * (d2 * d1) := by ac_rfl

theorem spherical_harmonic_m_range (l : Nat) : (2 * l + 1 : Nat) > 0 :=
  Nat.succ_pos (2 * l)

theorem radial_basis_separable_product (c1 c2 c3 : Int) :
    (c1 * c2) * c3 = c1 * (c2 * c3) := Int.mul_assoc c1 c2 c3

theorem four_integral_measure_norm_pos : (2 : Nat) * 2 = 4 := rfl

theorem estimator_unbiased_diff_zero (t_est t_true : Int) (h : t_est = t_true) :
    t_est - t_true = 0 := by rw [h, Int.sub_self]

theorem kurt_31_linear_combination_add (w1 w2 k1 k2 : Int) :
    w1 * k1 + w2 * k2 = w2 * k2 + w1 * k1 := Int.add_comm (w1 * k1) (w2 * k2)

theorem dirac_delta_zero_momentum_shift (k p : Int) :
    (k - p) + p = k := by
  rw [Int.sub_eq_add_neg]
  have z : -p + p = 0 := by rw [Int.add_comm (-p), ← Int.sub_eq_add_neg, Int.sub_self]
  rw [Int.add_assoc, z, Int.add_zero]

theorem complex_conjugate_flip_even (l : Int) :
    l + l = 2 * l := (Int.two_mul l).symm

theorem inverse_variance_sq_weight_pos (p : Int) (hp : 0 < p) :
    0 < p * p := Int.mul_pos hp hp

theorem angular_average_weight_nonneg (om w : Int) (ho : 0 <= om) (hw : 0 <= w) :
    0 <= om * w := Int.mul_nonneg ho hw

theorem bispectrum_vs_trispectrum_points : (3 : Nat) < 4 := Nat.le_refl 4

theorem separable_convolve_cost_lt_naive (c_sep c_naive : Int) (h : c_sep < c_naive) :
    0 < c_naive - c_sep := Int.sub_pos.mpr h

theorem isotropic_basis_m_sum_zero (m : Int) : m + (-m) = 0 := by
  rw [← Int.sub_eq_add_neg, Int.sub_self]

end IsotropicTrispectrumEstimator
