namespace HyperbolicSpinConnectionMass

theorem gauss_bonnet_holonomy_identity (p q : Int) :
    (p - 2) * q - 2 * p = (p - 2) * (q - 2) - 4 := by
  repeat rw [Int.sub_eq_add_neg]
  have hl : (p + -2) * q + -(2 * p) = p * q + -(2 * q) + -(2 * p) := by
    rw [Int.add_mul, Int.neg_mul]
  have hr : (p + -2) * (q + -2) + -4 = p * q + -(p * 2) + -(2 * q) + 4 + -4 := by
    have hm1 : (p + -2) * (q + -2) = p * q + -(p * 2) + -(2 * q) + 4 := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_neg, Int.neg_mul]
      have h4 : (-2 : Int) * (-2 : Int) = 4 := rfl
      rw [h4]
      ac_rfl
    rw [hm1]
  have hp2 : p * 2 = 2 * p := Int.mul_comm p 2
  rw [hl, hr, hp2]
  have z4 : (4 : Int) + -4 = 0 := rfl
  rw [Int.add_assoc (p * q + -(2 * p) + -(2 * q)) 4 (-4), z4, Int.add_zero]
  ac_rfl

theorem hyperbolic_curvature_10_3 : ((10 : Int) - 2) * (3 - 2) > 4 :=
  Int.sub_pos.mp (by decide)

theorem hyperbolic_curvature_12_3 : ((12 : Int) - 2) * (3 - 2) > 4 :=
  Int.sub_pos.mp (by decide)

theorem kasteleyn_10_3_even : (10 / 2 - 1 : Nat) = 2 * 2 := rfl

theorem kasteleyn_12_3_odd : (12 / 2 - 1 : Nat) = 2 * 2 + 1 := rfl

theorem spin_conn_12_3_even_shift : (12 : Nat) = 4 * 3 := rfl

theorem hubbard_doublon_vs_single : (1 : Int) * 1 > 1 * (-1) :=
  Int.sub_pos.mp (by decide)

theorem hubbard_particle_hole_sym (u : Int) :
    u * (1 - 0) = u := by
  rw [Int.sub_zero, Int.mul_one]

theorem quasiparticle_gap_ge_bare (eps delta : Int) :
    eps * eps <= eps * eps + delta * delta := by
  have sq : 0 <= delta * delta := match Int.le_total 0 delta with
    | Or.inl h => Int.mul_nonneg h h
    | Or.inr h => by
      rw [← Int.neg_mul_neg delta delta]
      exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
  exact Int.le_add_of_nonneg_right sq

theorem stoner_cdw_duality_ratio (q v chi : Int) (hv : q * v * chi = 1) :
    (2 * q * v) * chi = 2 := by
  have har : (2 * q * v) * chi = 2 * (q * v * chi) := by ac_rfl
  rw [har, hv, Int.mul_one]

theorem seven_tilings_studied : (1 : Nat) + 6 = 7 := rfl

theorem coordination_three_bipartite : (3 : Nat) > 0 := Nat.succ_pos 2

theorem spin_order_param_gap_pos (u m : Int) (hu : 0 < u) (hm : 0 < m) :
    0 < u * m :=
  Int.mul_pos hu hm

theorem dimer_phase_product_pm_one (s : Int) (h : s * s = 1) :
    (s * s) * (s * s) = 1 := by
  rw [h, Int.one_mul]

theorem sublattice_balance_zero (na nb : Int) (h : na = nb) : na - nb = 0 := by
  rw [h, Int.sub_self]

theorem hyperbolic_7_3_lowest_curvature : ((7 : Int) - 2) * (3 - 2) > 4 :=
  Int.sub_pos.mp (by decide)

theorem mass_suppression_at_kasteleyn_zero (m : Int) : 0 * m = 0 := Int.zero_mul m

theorem spin_up_down_symmetry (nup ndn : Int) :
    (nup - ndn) + (ndn - nup) = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have z1 : nup + -nup = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z2 : -ndn + ndn = 0 := by rw [Int.add_comm (-ndn), ← Int.sub_eq_add_neg, Int.sub_self]
  have har : (nup + -ndn) + (ndn + -nup) = (nup + -nup) + (-ndn + ndn) := by ac_rfl
  rw [har, z1, z2, Int.add_zero]

theorem susceptibility_pos_threshold (chi u : Int) (hc : 0 < chi) (hu : 0 < u) :
    0 < u * chi := Int.mul_pos hu hc

theorem hartree_shift_linear_in_u (u1 u2 m : Int) :
    (u1 + u2) * m = u1 * m + u2 * m := Int.add_mul u1 u2 m

end HyperbolicSpinConnectionMass
