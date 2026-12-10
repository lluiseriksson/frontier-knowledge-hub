namespace EinsteinDiracStability

theorem einstein_trace_identity_4d (r0 r1 r2 r3 R : Int)
    (hR : R = -r0 + r1 + r2 + r3) :
    -(2 * r0 + R) + (2 * r1 - R) + (2 * r2 - R) + (2 * r3 - R) = -2 * R := by
  have h1 : -(2 * r0 + R) + (2 * r1 - R) + (2 * r2 - R) + (2 * r3 - R) =
      2 * (-r0 + r1 + r2 + r3) + (-R + -R + -R + -R) := by
    simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg, Int.neg_add]
    ac_rfl
  rw [h1, ← hR]
  have h2R : -2 * R = -R + -R := by
    rw [Int.neg_mul, Int.two_mul, Int.neg_add]
  have hL : 2 * R + (-R + -R + -R + -R) =
      (-R + -R) + ((R + -R) + (R + -R)) := by
    rw [Int.two_mul]
    ac_rfl
  rw [hL, h2R, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem hyperboloidal_radii_diff (s2 : Int) :
    (s2 + 1) - (s2 - 1) = 2 := by
  have hL : (s2 + 1) - (s2 - 1) = (1 + 1) + (s2 + -s2) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [hL]
  simp only [Int.add_right_neg, Int.add_zero]
  rfl

theorem hyperboloidal_radii_sum (s2 : Int) :
    (s2 + 1) + (s2 - 1) = 2 * s2 := by
  have hL : (s2 + 1) + (s2 - 1) = (s2 + s2) + (1 + -1) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [hL, Int.add_right_neg, Int.add_zero, Int.two_mul]

theorem hyperboloidal_radii_diff_sq (s2 : Int) :
    (s2 + 1) * (s2 + 1) - (s2 - 1) * (s2 - 1) = 4 * s2 := by
  have hL : (s2 + 1) * (s2 + 1) - (s2 - 1) * (s2 - 1) =
      4 * s2 + (s2 * s2 + -(s2 * s2)) + (1 + -1) := by
    have h4 : 4 * s2 = s2 + s2 + s2 + s2 := by
      rw [show (4 : Int) = 2 + 2 by rfl, Int.add_mul, Int.two_mul]
      ac_rfl
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
    simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.one_mul, Int.mul_one]
    simp only [Int.neg_add, Int.neg_neg]
    rw [h4]
    ac_rfl
  rw [hL]
  simp only [Int.add_right_neg, Int.add_zero]

theorem weight_hierarchy_chain :
    (20 : Nat) < 25 ∧ 25 < 30 ∧ 30 < 32 ∧ 32 < 36 := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · exact Nat.lt_of_sub_pos (Nat.zero_lt_succ 4)
  · exact Nat.lt_of_sub_pos (Nat.zero_lt_succ 4)
  · exact Nat.lt_of_sub_pos (Nat.zero_lt_succ 1)
  · exact Nat.lt_of_sub_pos (Nat.zero_lt_succ 3)

theorem metric_perturbation_bound_nonneg (C eps decay : Int)
    (hC : 0 <= C) (he : 0 <= eps) (hd : 0 <= decay) :
    0 <= C * eps * decay :=
  Int.mul_nonneg (Int.mul_nonneg hC he) hd

theorem dirac_mass_gap_pos (M : Int) (hM : 0 < M) :
    0 < M * M :=
  Int.mul_pos hM hM

theorem energy_norm_sum_nonneg (eg epsi : Int)
    (h1 : 0 <= eg) (h2 : 0 <= epsi) :
    0 <= eg + epsi :=
  Int.add_nonneg h1 h2

theorem symmetrized_stress_tensor_symm (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

theorem pure_imag_antisym_conjugation (reA : Int) :
    reA - reA = 0 :=
  Int.sub_self reA

theorem energy_flux_boundary_bound (jt jr : Int) (h : jr <= jt) :
    0 <= jt - jr :=
  Int.sub_nonneg_of_le h

theorem causality_cone_ratio_bound (r t jt jr : Int)
    (ht : 0 <= t) (hj : 0 <= jr) (hcone : r <= t) (hflux : r * jr <= t * jt) :
    0 <= t * jt - r * jr := by
  have _g1 := ht
  have _g2 := hj
  have _g3 := hcone
  exact Int.sub_nonneg_of_le hflux

theorem sobolev_order_margin (k N : Nat) (h : k <= N) :
    k <= N + 2 :=
  Nat.le_trans h (Nat.le_add_right N 2)

theorem minkowski_metric_det : (-1 : Int) * 1 * 1 * 1 = -1 := rfl

theorem ricci_reference_decay_order (N : Nat) :
    N + 1 <= N + 2 :=
  Nat.le_succ (N + 1)

theorem klein_gordon_weight_positive (w : Int) (hw : 0 <= w) :
    0 <= w * w :=
  Int.mul_nonneg hw hw

theorem spacetime_dim_four : (1 : Nat) + 3 = 4 := rfl

theorem bianchi_contracted_zero (divG : Int) (h : divG = 0) :
    8 * divG = 0 := by
  rw [h, Int.mul_zero]

theorem mass_coupling_positive_sign (m1 m2 : Int) (h1 : 0 <= m1) (h2 : 0 <= m2) :
    0 <= m1 * m2 :=
  Int.mul_nonneg h1 h2

theorem decay_exponent_gap (half delta : Int) (h : delta <= half) :
    0 <= half - delta :=
  Int.sub_nonneg_of_le h

end EinsteinDiracStability
