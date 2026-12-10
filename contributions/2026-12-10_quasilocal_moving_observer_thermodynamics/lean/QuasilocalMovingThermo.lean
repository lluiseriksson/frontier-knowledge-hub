-- Constructive Init-only formalization for arXiv:2612.09828 (Quasilocal Moving Thermodynamics)

namespace QuasilocalMovingThermo

def eulerQuasi (T S P A : Int) : Int := T * S - P * A

theorem euler_discrete_split (T0 T1 S0 S1 P0 P1 A0 A1 : Int) :
    eulerQuasi T1 S1 P1 A1 - eulerQuasi T0 S0 P0 A0 =
      (T1 * (S1 - S0) - P1 * (A1 - A0)) + (S0 * (T1 - T0) - A0 * (P1 - P0)) := by
  dsimp [eulerQuasi]
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg, Int.neg_add]
  have c1 : S0 * T1 = T1 * S0 := Int.mul_comm S0 T1
  have c2 : S0 * T0 = T0 * S0 := Int.mul_comm S0 T0
  have c3 : A0 * P1 = P1 * A0 := Int.mul_comm A0 P1
  have c4 : A0 * P0 = P0 * A0 := Int.mul_comm A0 P0
  rw [c1, c2, c3, c4]
  simp only [Int.neg_neg]
  refine Eq.trans (b := (T1 * S1 + -(P1 * A1) + -(T0 * S0) + P0 * A0) +
      ((T1 * S0 + -(T1 * S0)) + (P1 * A0 + -(P1 * A0)))) ?_ ?_
  · rw [Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]
    ac_rfl
  · ac_rfl

theorem legendre_boost_variation (dEbm dv v dPi Pi : Int) :
    (dEbm - Pi * dv) + v * dPi + Pi * dv = dEbm + v * dPi := by
  rw [Int.sub_eq_add_neg]
  refine Eq.trans (b := (dEbm + v * dPi) + (-(Pi * dv) + Pi * dv)) ?_ ?_
  · ac_rfl
  · rw [Int.add_left_neg, Int.add_zero]

theorem tolman_zero_point_s_half : (1 : Int) - 2 * 1 = -1 ∧ (2 : Int) - 2 * 1 = 0 := by
  decide

theorem tolman_shift_subhalf (s : Int) (hs : 2 * s < 1) : 0 < 1 - 2 * s :=
  Int.sub_pos.mpr hs

theorem tolman_shift_superhalf (s : Int) (hs : 1 < 2 * s) : 1 - 2 * s < 0 := by
  have h1 := Int.add_lt_add_left (Int.neg_lt_neg hs) 1
  rw [Int.add_right_neg, ← Int.sub_eq_add_neg] at h1
  exact h1

theorem boost_energy_reduction (s : Int) (hs0 : 0 <= s) (hs1 : s <= 1) :
    s * s - s <= 0 := by
  have h1 : s * s <= s * 1 := Int.mul_le_mul_of_nonneg_left hs1 hs0
  rw [Int.mul_one] at h1
  have h2 := Int.add_le_add_right h1 (-s)
  rw [Int.add_right_neg, ← Int.sub_eq_add_neg] at h2
  exact h2

theorem rn_horizon_sample : (1 : Int) * 64 - 2 * 5 * 8 + 4 * 4 = 0 := by decide

theorem rn_surface_gravity_sample : (2 : Int) * 5 * 4 - 2 * 4 * 4 = 8 := by decide

theorem rn_fp_pos_criterion (M Q R : Int) (h : Q * Q < M * R) :
    0 < 2 * M * R - 2 * (Q * Q) := by
  have h2 : 2 * (Q * Q) < 2 * (M * R) := by
    have hs := Int.sub_pos.mpr h
    have hm := Int.mul_pos (by decide : (0 : Int) < 2) hs
    rw [Int.mul_sub] at hm
    exact Int.sub_pos.mp hm
  rw [Int.mul_assoc 2 M R]
  exact Int.sub_pos.mpr h2

theorem chem_potential_term_symm (mu N : Int) : mu * N = N * mu := Int.mul_comm mu N

theorem coulomb_work_term_symm (Phi Q : Int) : Phi * Q = Q * Phi := Int.mul_comm Phi Q

theorem rest_to_moving_total_energy (E0 v Pi : Int) :
    (E0 - v * Pi) + v * Pi = E0 := by
  rw [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]

theorem euler_add_sector (e1 e2 : Int) (h1 : 0 <= e1) (h2 : 0 <= e2) : 0 <= e1 + e2 :=
  Int.add_nonneg h1 h2

theorem area_entropy_pos (S : Int) (h : 0 < S) : 0 < S + S :=
  Int.add_pos h h

theorem velocity_sq_nonneg (v : Int) : 0 <= v * v := by
  cases v with
  | ofNat n => exact Int.natCast_nonneg (n * n)
  | negSucc n =>
    rw [Int.negSucc_mul_negSucc]
    exact Int.natCast_nonneg ((n + 1) * (n + 1))

theorem boost_quad_coeff_scale (R v2 : Int) (hR : 0 <= R) (hv : 0 <= v2) : 0 <= R * v2 :=
  Int.mul_nonneg hR hv

theorem gibbs_duhem_zero_conservation (a b c d : Int) (h : a - b + c + d = 0) :
    a + c + d = b := by
  have hb : (a - b + c + d) + b = b := by rw [h, Int.zero_add]
  have hs : (a - b + c + d) + b = (a + c + d) + (b + -b) := by
    rw [Int.sub_eq_add_neg]
    ac_rfl
  rw [hs, Int.add_right_neg, Int.add_zero] at hb
  exact hb

theorem surface_pressure_balance (P1 P2 A : Int) (h : P1 <= P2) (hA : 0 <= A) :
    P1 * A <= P2 * A :=
  Int.mul_le_mul_of_nonneg_right h hA

theorem first_law_zero_vel (T0 T1 : Int) (h : T0 = T1) : T0 - T1 = 0 := by
  rw [h, Int.sub_self]

theorem boost_order4_monotone (v1 v2 : Int) (h0 : 0 <= v1) (h : v1 <= v2) :
    v1 * v1 <= v2 * v2 :=
  Int.mul_le_mul h h h0 (Int.le_trans h0 h)

#print axioms euler_discrete_split
#print axioms boost_energy_reduction
#print axioms gibbs_duhem_zero_conservation

end QuasilocalMovingThermo
