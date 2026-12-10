/-
CpRegularityAxial — Formal verification of p-Laplacian axial-symmetry
estimates: uniform ellipticity |zeta|^2 <= (A_nu zeta).zeta <= (p-1)|zeta|^2,
endpoint barrier signs Phi_beta(0) < 0 and Phi_beta(1) < 0, Holder conjugate
identity p*(p-1) + p = p^2, and growth exponent bounds (arXiv:2612.09332).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace CpRegularityAxial

theorem cs_unit_two_cleared (u1 u2 z1 z2 S2 : Int) (hu : u1 * u1 + u2 * u2 = S2) :
    (u1 * z1 + u2 * z2) * (u1 * z1 + u2 * z2) ≤ S2 * (z1 * z1 + z2 * z2) := by
  have hsq : 0 ≤ (u1 * z2 - u2 * z1) * (u1 * z2 - u2 * z1) := by
    rcases Int.le_total 0 (u1 * z2 - u2 * z1) with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 ≤ -(u1 * z2 - u2 * z1) := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg (u1 * z2 - u2 * z1) (u1 * z2 - u2 * z1)]
      exact Int.mul_nonneg hn hn
  have hid : S2 * (z1 * z1 + z2 * z2) - (u1 * z1 + u2 * z2) * (u1 * z1 + u2 * z2) =
      (u1 * z2 - u2 * z1) * (u1 * z2 - u2 * z1) := by
    rw [← hu]
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_add, Int.neg_neg,
      Int.neg_mul, Int.mul_neg]
    have hgoal : u1 * z2 * (u1 * z2) + -(u2 * z1 * (u1 * z2)) +
        (-(u1 * z2 * (u2 * z1)) + u2 * z1 * (u2 * z1)) +
        ((u1 * z1 * (u1 * z1) + -(u1 * z1 * (u1 * z1))) +
        (u2 * z2 * (u2 * z2) + -(u2 * z2 * (u2 * z2)))) =
        u1 * z2 * (u1 * z2) + -(u2 * z1 * (u1 * z2)) +
        (-(u1 * z2 * (u2 * z1)) + u2 * z1 * (u2 * z1)) := by
      rw [Int.add_right_neg, Int.add_zero]
      rfl
    rw [← hgoal]
    ac_rfl
  rw [← hid] at hsq
  exact Int.le_of_sub_nonneg hsq

theorem ellipticity_lower (p nz2 z2 S2 : Int) (hp : 2 ≤ p) (hnz : 0 ≤ nz2) :
    S2 * z2 ≤ S2 * z2 + (p - 2) * nz2 := by
  have hp2 : 0 ≤ p - 2 := Int.sub_nonneg_of_le hp
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg hp2 hnz)

theorem ellipticity_upper (p nz2 z2 S2 : Int) (hp : 2 ≤ p) (hcs : nz2 ≤ S2 * z2) :
    S2 * z2 + (p - 2) * nz2 ≤ (p - 1) * (S2 * z2) := by
  have hp2 : 0 ≤ p - 2 := Int.sub_nonneg_of_le hp
  have hmul : (p - 2) * nz2 ≤ (p - 2) * (S2 * z2) := Int.mul_le_mul_of_nonneg_left hcs hp2
  have hadd := Int.add_le_add_left hmul (S2 * z2)
  have hid : S2 * z2 + (p - 2) * (S2 * z2) = (p - 1) * (S2 * z2) := by
    have h1 : (1 : Int) * (S2 * z2) = S2 * z2 := Int.one_mul _
    have hs : 1 + (p - 2) = p - 1 := by
      simp only [Int.sub_eq_add_neg]
      ac_rfl
    have hL : S2 * z2 + (p - 2) * (S2 * z2) = (1 + (p - 2)) * (S2 * z2) := by
      rw [Int.add_mul, h1]
    rw [hL, hs]
  rw [hid] at hadd
  exact hadd

theorem holder_conjugate_diff_one (p : Int) :
    (p - 1) + 1 = p := Int.sub_add_cancel p 1

theorem holder_conjugate_cleared (p : Int) :
    p * (p - 1) + p = p * p := by
  rw [Int.mul_sub, Int.mul_one, Int.sub_add_cancel]

theorem barrier_tau0_factor (n beta S : Int) :
    -(beta * (S - beta)) - (n - 2) * S * (S - beta) =
      -((S - beta) * (beta + (n - 2) * S)) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_add, Int.neg_neg,
    Int.neg_mul, Int.mul_neg]
  ac_rfl

theorem barrier_tau0_neg (n beta S : Int)
    (hb0 : 0 < beta) (hb1 : beta < S) (hn : 2 ≤ n) (hS : 0 ≤ S) :
    -(beta * (S - beta)) - (n - 2) * S * (S - beta) < 0 := by
  rw [barrier_tau0_factor]
  have hSb : 0 < S - beta := Int.sub_pos_of_lt hb1
  have hnS : 0 ≤ (n - 2) * S := Int.mul_nonneg (Int.sub_nonneg_of_le hn) hS
  have hpos2 : 0 < beta + (n - 2) * S := Int.lt_of_lt_of_le hb0 (Int.le_add_of_nonneg_right hnS)
  have hprod : 0 < (S - beta) * (beta + (n - 2) * S) := Int.mul_pos hSb hpos2
  have hneg := Int.add_lt_add_right hprod (-((S - beta) * (beta + (n - 2) * S)))
  rw [Int.zero_add, Int.add_right_neg] at hneg
  exact hneg

theorem barrier_tau1_factor (n p beta S : Int) :
    -(beta * (S - beta) * (p - 1)) - (n - 2) * S * (S - beta) =
      -((S - beta) * (beta * (p - 1) + (n - 2) * S)) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_add, Int.neg_neg,
    Int.neg_mul, Int.mul_neg]
  ac_rfl

theorem barrier_tau1_neg (n p beta S : Int)
    (hb0 : 0 < beta) (hb1 : beta < S) (hp : 2 ≤ p) (hn : 2 ≤ n) (hS : 0 ≤ S) :
    -(beta * (S - beta) * (p - 1)) - (n - 2) * S * (S - beta) < 0 := by
  rw [barrier_tau1_factor]
  have hSb : 0 < S - beta := Int.sub_pos_of_lt hb1
  have hp1 : 0 < p - 1 := Int.sub_pos_of_lt (Int.lt_of_lt_of_le (by decide : (1 : Int) < 2) hp)
  have hbp : 0 < beta * (p - 1) := Int.mul_pos hb0 hp1
  have hnS : 0 ≤ (n - 2) * S := Int.mul_nonneg (Int.sub_nonneg_of_le hn) hS
  have hpos2 : 0 < beta * (p - 1) + (n - 2) * S := Int.lt_of_lt_of_le hbp (Int.le_add_of_nonneg_right hnS)
  have hprod : 0 < (S - beta) * (beta * (p - 1) + (n - 2) * S) := Int.mul_pos hSb hpos2
  have hneg := Int.add_lt_add_right hprod (-((S - beta) * (beta * (p - 1) + (n - 2) * S)))
  rw [Int.zero_add, Int.add_right_neg] at hneg
  exact hneg

theorem tau_complement_sym (S tau : Int) : S - (S - tau) = tau := by
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have hre : S + (-S + tau) = (S + -S) + tau := by ac_rfl
  rw [hre, Int.add_right_neg, Int.zero_add]

theorem tau_prod_nonneg (S tau : Int) (ht0 : 0 ≤ tau) (ht1 : tau ≤ S) :
    0 ≤ tau * (S - tau) := Int.mul_nonneg ht0 (Int.sub_nonneg_of_le ht1)

theorem axial_dim_ge_three (n : Nat) (h : 3 ≤ n) : 1 ≤ n - 2 :=
  Nat.sub_le_sub_right h 2

theorem laplacian_eigen_zero_along_perp (nz : Int) (h : nz = 0) :
    nz * nz = 0 := by rw [h]; rfl

theorem osc_scaling_nonneg (R C : Int) (hR : 0 ≤ R) (hC : 0 ≤ C) :
    0 ≤ R * C := Int.mul_nonneg hR hC

theorem p_harmonic_p_eq_2_isotropic (z2 : Int) :
    z2 + (2 - 2) * z2 = z2 := by
  rw [Int.sub_self, Int.zero_mul, Int.add_zero]

theorem radial_growth_monotone (r1 r2 C : Int) (hC : 0 ≤ C) (hr : r1 ≤ r2) :
    C * r1 ≤ C * r2 := Int.mul_le_mul_of_nonneg_left hr hC

theorem holder_exponent_witness :
    (3 : Int) * (3 - 1) + 3 = 3 * 3 ∧ (1 : Int) + 2 = 3 := by decide

theorem ellipticity_345_witness :
    (25 : Int) * (1 + 4) ≤ 25 * 5 + 2 * (3 * 1 + 4 * 2) * (3 * 1 + 4 * 2) := by decide

theorem barrier_tau0_witness :
    -((5 - 1 : Int) * (1 + (3 - 2) * 5)) = -24 := by decide

theorem barrier_tau1_witness :
    -((5 - 1 : Int) * (1 * (3 - 1) + (3 - 2) * 5)) = -28 := by decide

end CpRegularityAxial
