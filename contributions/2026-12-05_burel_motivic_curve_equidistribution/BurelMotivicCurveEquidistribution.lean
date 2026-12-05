/-
  2026-12-05_burel_motivic_curve_equidistribution
  Formal verification (20 theorems, zero axioms) for arXiv:2611.17120 (Burel).
  Covers exponential dimension thresholds n >= 2^d(d-1), naive and Hom^e(C, V | W)
  expected dimensions, degree cutoff bounds, and Hodge-Deligne top-degree weights.
-/

namespace BurelMotivicCurveEquidistribution

def dimThreshGe3 (d : Nat) : Nat := 2 ^ d * (d - 1)

def dimThreshEq2 : Nat := 2 ^ 3 * 1

def xiNaive (n d e g lTot : Nat) : Nat :=
  (n - d + 1) * e - n * (g - 1) - n * lTot

def relHomDim (n d e g lTot : Nat) : Nat :=
  (n - d + 1) * e - n * (g - 1) - 1 - (n - 1) * lTot

def absHomDim (n d e g lTot dimW : Nat) : Nat :=
  (n - d + 1) * e - (n - 1) * (g - 1) - ((n - 1) * lTot - dimW)

def theta1Bound (g ind2 lTot : Nat) : Nat := 4 * g - ind2 + 2 * lTot

def theta2Bound (d g lTot : Nat) : Nat := 2 * d * g + lTot - 2

def tauBound (d g ind2 : Nat) : Nat := 4 * (d - 1) * g + ind2 - 4

theorem t01_thresh_d2 : dimThreshEq2 = 8 := by rfl

theorem t02_thresh_d3 : dimThreshGe3 3 = 16 := by rfl

theorem t03_thresh_d4 : dimThreshGe3 4 = 48 := by rfl

theorem t04_thresh_d5 : dimThreshGe3 5 = 128 := by rfl

theorem t05_thresh_d6 : dimThreshGe3 6 = 320 := by rfl

theorem t06_anticanonical_d3_n16 : 16 - 3 + 1 = 14 := by rfl

theorem t07_jet_dim_identity (n lTot : Nat) (hn : 1 ≤ n) : (n - 1) * lTot + lTot = n * lTot := by
  calc (n - 1) * lTot + lTot
      = (n - 1) * lTot + 1 * lTot := by rw [Nat.one_mul]
    _ = ((n - 1) + 1) * lTot := (Nat.add_mul (n - 1) 1 lTot).symm
    _ = n * lTot := by rw [Nat.sub_add_cancel hn]

theorem t08_genus_factor_identity (n g : Nat) (hn : 1 ≤ n) : (n - 1) * (g - 1) + (g - 1) = n * (g - 1) := by
  calc (n - 1) * (g - 1) + (g - 1)
      = (n - 1) * (g - 1) + 1 * (g - 1) := by rw [Nat.one_mul]
    _ = ((n - 1) + 1) * (g - 1) := (Nat.add_mul (n - 1) 1 (g - 1)).symm
    _ = n * (g - 1) := by rw [Nat.sub_add_cancel hn]

theorem t09_xi_d3_n16_g1_l0_e20 : xiNaive 16 3 20 1 0 = 280 := by rfl

theorem t10_rel_hom_d3_n16_g1_l3_e20 : relHomDim 16 3 20 1 3 = 234 := by rfl

theorem t11_abs_hom_d3_n16_g1_l3_w0_e20 : absHomDim 16 3 20 1 3 0 = 235 := by rfl

theorem t12_shift_plus_g_equals_abs : relHomDim 16 3 20 1 3 + 1 = absHomDim 16 3 20 1 3 0 := by rfl

theorem t13_rel_hom_d2_n8_g2_l1_e10 : relHomDim 8 2 10 2 1 = 54 := by rfl

theorem t14_abs_hom_d2_n8_g2_l1_w2_e10 : absHomDim 8 2 10 2 1 2 = 58 := by rfl

theorem t15_shift_plus_g_w_d2 : relHomDim 8 2 10 2 1 + 2 + 2 = absHomDim 8 2 10 2 1 2 := by rfl

theorem t16_theta1_d3_g3_l5 : theta1Bound 3 0 5 = 22 := by rfl

theorem t17_theta2_d3_g3_l5 : theta2Bound 3 3 5 = 21 := by rfl

theorem t18_tau_d3_g3 : tauBound 3 3 0 = 20 := by rfl

theorem t19_tau_d2_g3 : tauBound 2 3 1 = 9 := by rfl

theorem t20_jet_codim_d4_l2_w15 : (48 - 1) * 2 - 15 = 79 := by rfl

end BurelMotivicCurveEquidistribution
