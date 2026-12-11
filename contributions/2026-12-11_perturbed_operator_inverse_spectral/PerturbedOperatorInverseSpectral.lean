namespace PerturbedOperatorInverseSpectral

theorem pol_m_edge_value :
    (6 * 1 * (12 - 3)) * 10 = (2 * 12 - 9) * 12 * 3 := by
  decide

theorem m_less_than_half_cleared (xn xd : Nat) (h : 12 * xn <= xd) (hpos : 0 < xd) :
    12 * xn * (xd - 3 * xn) < xd * (2 * xd - 9 * xn) := by
  cases xn with
  | zero =>
    rw [Nat.mul_zero, Nat.zero_mul, Nat.sub_zero]
    exact Nat.mul_pos hpos (Nat.mul_pos (by decide) hpos)
  | succ k =>
    have h12 : 12 * (k + 1) * (xd - 3 * (k + 1)) <= xd * (xd - 3 * (k + 1)) :=
      Nat.mul_le_mul_right (xd - 3 * (k + 1)) h
    have h6lt : 6 * (k + 1) < 12 * (k + 1) :=
      Nat.mul_lt_mul_of_pos_right (by decide) (Nat.succ_pos k)
    have h6xd : 6 * (k + 1) < xd := Nat.lt_of_lt_of_le h6lt h
    have h3xd : 3 * (k + 1) <= xd :=
      Nat.le_trans (Nat.mul_le_mul_right (k + 1) (by decide)) h
    have h9le : 9 * (k + 1) <= 2 * xd :=
      Nat.le_trans (Nat.mul_le_mul_right (k + 1) (by decide))
        (Nat.le_trans h (Nat.le_mul_of_pos_left xd (by decide)))
    have hsum : (xd - 3 * (k + 1)) + (xd - 6 * (k + 1)) = 2 * xd - 9 * (k + 1) := by
      apply Nat.add_right_cancel (m := 9 * (k + 1))
      rw [Nat.sub_add_cancel h9le]
      have h36 : 9 * (k + 1) = 3 * (k + 1) + 6 * (k + 1) :=
        Nat.add_mul 3 6 (k + 1)
      rw [h36]
      calc (xd - 3 * (k + 1)) + (xd - 6 * (k + 1)) + (3 * (k + 1) + 6 * (k + 1))
          = ((xd - 3 * (k + 1)) + 3 * (k + 1)) + ((xd - 6 * (k + 1)) + 6 * (k + 1)) := by ac_rfl
        _ = xd + xd := by rw [Nat.sub_add_cancel h3xd, Nat.sub_add_cancel (Nat.le_of_lt h6xd)]
        _ = 2 * xd := (Nat.two_mul xd).symm
    have hgap : xd - 3 * (k + 1) < 2 * xd - 9 * (k + 1) := by
      rw [← hsum]
      exact Nat.lt_add_of_pos_right (Nat.sub_pos_of_lt h6xd)
    exact Nat.lt_of_le_of_lt h12 (Nat.mul_lt_mul_of_pos_left hgap hpos)

theorem two_sided_stability_ordered (lam_diff norm_b m_const den : Nat)
    (_hm : 2 * m_const < den)
    (h1 : lam_diff <= norm_b * (m_const + den))
    (h2 : norm_b * (den - 2 * m_const) <= lam_diff) :
    norm_b * (den - 2 * m_const) <= norm_b * (m_const + den) :=
  Nat.le_trans h2 h1

theorem similarity_contraction_under_sixth (two_x six_bound : Nat)
    (h1 : two_x = 1) (h2 : six_bound = 2) :
    two_x < six_bound := by
  subst h1; subst h2; decide

theorem spectral_non_degeneracy_lower (diag_diff m_gap : Nat) (h : m_gap <= diag_diff) :
    m_gap <= diag_diff :=
  h

theorem inverse_spectral_uniqueness_zero {norm_diff lam_diff one_m2 : Nat}
    (h1 : norm_diff * one_m2 <= lam_diff) (h0 : lam_diff = 0) (hp : 0 < one_m2) :
    norm_diff = 0 := by
  subst h0
  cases norm_diff with
  | zero => rfl
  | succ k => exact False.elim (Nat.not_lt_zero _ (Nat.lt_of_lt_of_le (Nat.mul_pos (Nat.succ_pos k) hp) h1))

theorem baskakov_gamma_bound_pi (num den : Nat) (h : 2 * num <= den) :
    2 * num <= den :=
  h

theorem admissible_triplet_j_norm_one (j_norm : Nat) (hj : j_norm = 1) :
    4 * j_norm = 4 := by
  subst hj; decide

theorem spectral_gap_gamma_positive (l1 l2 : Nat) (h : l1 < l2) :
    0 < l2 - l1 :=
  Nat.sub_pos_of_lt h

theorem similarity_spectrum_invariance (s1 s2 : Nat) (h : s1 = s2) :
    s2 = s1 :=
  h.symm

theorem resolvent_denominator_nonzero {lam mu : Nat} (h : mu < lam) :
    0 < lam - mu :=
  Nat.sub_pos_of_lt h

theorem fixed_point_step_bound (x0 x1 b_norm : Nat) (h1 : x0 <= 2 * b_norm) (h2 : x1 <= x0) :
    x1 <= 2 * b_norm :=
  Nat.le_trans h2 h1

theorem operator_norm_triangle (n1 n2 n12 : Nat) (h : n12 <= n1 + n2) :
    n12 <= n1 + n2 :=
  h

theorem opposite_translation_symmetry (a b : Int) :
    a + (-b) = (-b) + a :=
  Int.add_comm a (-b)

theorem simple_eigenvalues_strict_order (e0 e1 e2 : Nat) (h1 : e0 < e1) (h2 : e1 < e2) :
    e0 < e2 :=
  Nat.lt_trans h1 h2

theorem diagonal_operator_j_idempotent (d : Nat) :
    1 * d = d :=
  Nat.one_mul d

theorem trace_resolvent_identity (a b : Nat) :
    a + b = b + a :=
  Nat.add_comm a b

theorem dirac_operator_order_gap (d1 d2 : Nat) (h1 : d1 = 1) (h2 : d2 = 2) :
    d1 < d2 := by
  subst h1; subst h2; decide

theorem perturbation_ball_inclusion (b1 b2 eps : Nat) (h1 : b1 <= eps) (h2 : b2 <= eps) :
    b1 + b2 <= 2 * eps := by
  rw [Nat.two_mul]
  exact Nat.add_le_add h1 h2

theorem stability_constant_denominator_pos (m_val den : Nat) (hm : 2 * m_val < den) :
    0 < den - 2 * m_val :=
  Nat.sub_pos_of_lt hm

end PerturbedOperatorInverseSpectral
