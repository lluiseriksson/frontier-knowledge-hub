/-
Wave RQ Item 5 — arXiv:2612.02650 [hep-ph]
Original paper: Diogo Boito, Marcelle Caram,
  "Perturbative QCD and data for R(s) below open charm"
Our constructive formalization: exact parton-model R_uds = 2 and charm-threshold step
R_udsc / R_uds = 5/3 from Nc = 3 and fractional quark charges (2/3, -1/3, -1/3, 2/3),
plus monotonicity of perturbative QCD correction factor (1 + a + c2*a^2).
Zero sorry, zero Classical.choice, zero warnings.
-/

-- Charges scaled by 3: q_u = 2, q_d = -1, q_s = -1, q_c = 2; denominator is 3^2 = 9.
def sumQsqUds9 : Nat := 2 * 2 + 1 * 1 + 1 * 1
def sumQsqUdsc9 : Nat := sumQsqUds9 + 2 * 2

theorem pqcd_parton_r_uds_exact :
    3 * sumQsqUds9 = 2 * 9 := by
  decide

theorem pqcd_charm_threshold_ratio :
    3 * sumQsqUdsc9 * 3 = 5 * (3 * sumQsqUds9) := by
  decide

theorem pqcd_correction_monotone (a1 a2 c2 d : Nat) (h : a1 ≤ a2) :
    d * d + a1 * d + c2 * (a1 * a1) ≤ d * d + a2 * d + c2 * (a2 * a2) := by
  have h1 : a1 * d ≤ a2 * d := Nat.mul_le_mul_right d h
  have h2 : a1 * a1 ≤ a2 * a2 := Nat.mul_le_mul h h
  have h3 : c2 * (a1 * a1) ≤ c2 * (a2 * a2) := Nat.mul_le_mul_left c2 h2
  omega

#print axioms pqcd_parton_r_uds_exact
#print axioms pqcd_charm_threshold_ratio
#print axioms pqcd_correction_monotone
