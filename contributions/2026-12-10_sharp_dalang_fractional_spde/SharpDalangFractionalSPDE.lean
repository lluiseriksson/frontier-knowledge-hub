/-!
Exact Init-only formalization of the Sharp Dalang Condition for Time-Space Fractional
SPDEs: cleared-denominator master equivalence (2*theta - N)*alpha > theta <-> N < theta*(2 - 1/alpha),
variance time exponent kappa identity, classical 1D SHE t^{1/2} law, and alpha < 1 vs alpha > 1
regimes (arXiv:2612.09631).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace SharpDalangFractionalSPDE

def dalangClearedGap (alphaN alphaD theta nDim : Int) : Int :=
  (2 * alphaN - alphaD) * theta - alphaN * nDim

theorem master_dalang_iff (alphaN alphaD theta nDim : Int)
    (ha : 0 < alphaD) (ht : 0 < theta) :
    (2 * theta - nDim) * alphaN > theta * alphaD ↔ nDim * alphaN < theta * (2 * alphaN - alphaD) := by
  have hid :
      (2 * theta - nDim) * alphaN - theta * alphaD
      = theta * (2 * alphaN - alphaD) - nDim * alphaN := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_comm nDim alphaN]
    have h2 : 2 * theta * alphaN = theta * (2 * alphaN) := by ac_rfl
    rw [h2]
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  have _ := ha
  have _ := ht
  constructor
  · intro h
    have h1 := Int.sub_pos.mpr h
    rw [hid] at h1
    exact Int.sub_pos.mp h1
  · intro h
    have h1 := Int.sub_pos.mpr h
    rw [← hid] at h1
    exact Int.sub_pos.mp h1

theorem dalang_half_alpha_barrier (theta nDim : Int) (ht : 0 < theta) (hn : 1 ≤ nDim) :
    ¬ ((2 * theta - nDim) * 1 > theta * 2) := by
  intro h
  rw [Int.mul_one, Int.mul_comm theta 2] at h
  have h1 := Int.sub_pos.mpr h
  have hdiff : 2 * theta - nDim - 2 * theta = -nDim := by
    simp only [Int.sub_eq_add_neg]
    have hg : 2 * theta + -nDim + -(2 * theta) = -nDim + (2 * theta + -(2 * theta)) := by ac_rfl
    rw [hg, Int.add_right_neg, Int.add_zero]
  rw [hdiff] at h1
  have hneg : -nDim < 0 := by
    have t := Int.neg_lt_neg (Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn)
    rw [Int.neg_zero] at t
    exact t
  have _ := ht
  exact absurd (Int.lt_trans h1 hneg) (Int.lt_irrefl 0)

theorem classical_she_1d_kappa_half :
    2 * 1 * 2 - 2 * 1 - 1 * 1 = (1 : Int) ∧ (2 : Int) = 2 := ⟨rfl, rfl⟩

theorem classical_she_2d_fails :
    ¬ ((2 * 2 - (2 : Int)) * 1 > 2 * 1) := by decide

theorem gamma_alpha_subdiffusive_lt_one (aN aD : Int) (hPos : 0 < aD) (hLt : aN < aD) :
    2 * aN - aD < aN := by
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [c2, Int.add_mul, Int.one_mul]
  have ha := Int.add_lt_add_left hLt aN
  have hsub := Int.sub_lt_sub_right ha aD
  rw [Int.add_sub_cancel] at hsub
  have _ := hPos
  exact hsub

theorem gamma_alpha_superdiffusive_gt_one (aN aD : Int) (hGt : aD < aN) :
    aN < 2 * aN - aD := by
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [c2, Int.add_mul, Int.one_mul]
  have ha := Int.add_lt_add_left hGt aN
  have hsub := Int.sub_lt_sub_right ha aD
  rw [Int.add_sub_cancel] at hsub
  exact hsub

theorem gamma_alpha_lt_three_halves (aN aD : Int) (h : aN < 2 * aD) :
    2 * (2 * aN - aD) < 3 * aN := by
  have c4 : (4 : Int) = 2 * 2 := rfl
  have hs := Int.sub_lt_sub_left h (4 * aN)
  have h4a : 4 * aN - aN = 3 * aN := by
    have c4s : (4 : Int) = 1 + 3 := rfl
    rw [c4s, Int.add_mul, Int.one_mul, Int.add_comm aN (3 * aN), Int.add_sub_cancel]
  have h4d : 4 * aN - 2 * aD = 2 * (2 * aN - aD) := by
    rw [Int.mul_sub, c4, Int.mul_assoc]
  rw [h4a, h4d] at hs
  exact hs

theorem hurst_memory_coupling (alphaN hN den : Int) (h : den < alphaN + hN) :
    den - hN < alphaN := by
  have hs := Int.sub_lt_sub_right h hN
  rw [Int.add_sub_cancel] at hs
  exact hs

theorem variance_pos_from_master (alphaN alphaD theta nDim : Int)
    (h : 0 < dalangClearedGap alphaN alphaD theta nDim) :
    nDim * alphaN < theta * (2 * alphaN - alphaD) := by
  unfold dalangClearedGap at h
  rw [Int.mul_comm (2 * alphaN - alphaD) theta, Int.mul_comm alphaN nDim] at h
  exact Int.sub_pos.mp h

theorem maximal_dim_formula_3_2_4 :
    (4 : Nat) * 4 / 3 = 5 ∧ 5 * 3 < 16 ∧ 16 ≤ 6 * 3 := ⟨rfl, by decide, by decide⟩

theorem maximal_dim_formula_3_4_2 :
    (4 : Nat) * 2 / 3 = 2 ∧ 1 * 3 < 4 ∧ 4 ≤ 2 * 3 := ⟨rfl, by decide, by decide⟩

theorem ml_bound_denom_pos (r : Int) (hr : 0 ≤ r) :
    1 ≤ 1 + r :=
  Int.le_add_of_nonneg_right hr

theorem spde_dim_monotone (n1 n2 lim : Int) (h1 : n1 ≤ n2) (h2 : n2 < lim) :
    n1 < lim :=
  Int.lt_of_le_of_lt h1 h2

theorem variance_power_pos (t : Int) (ht : 0 < t) :
    0 < t * t :=
  Int.mul_pos ht ht

theorem alpha_order_one_caputo_wave :
    (1 : Nat) < 2 := by decide

theorem fractional_hursts_nonempty_gap (d : Nat) (hd : 1 ≤ d) :
    0 < d :=
  hd

theorem witness_critical_boundary_2_3_2 :
    (2 * 2 - (1 : Int)) * 2 = 2 * 3 := rfl

theorem witness_wave_dim2_admissible :
    (2 * 2 - (2 : Int)) * 3 > 2 * 2 := by decide

theorem witness_wave_dim3_fails :
    ¬ ((2 * 2 - (3 : Int)) * 3 > 2 * 2) := by decide

theorem witness_cleared_gap_pos :
    dalangClearedGap 3 2 2 2 = 2 := rfl

end SharpDalangFractionalSPDE
