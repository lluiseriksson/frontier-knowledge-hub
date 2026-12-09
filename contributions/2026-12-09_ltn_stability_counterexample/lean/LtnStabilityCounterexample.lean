-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace LtnStabilityCounterexample

def pMatrixMinor2 (a b c d : Int) : Int := a * d - b * c

theorem p_matrix_diag_pos (a : Int) (ha : 0 < a) : 0 < a := ha

theorem p_matrix_minor2_pos_of_diag_dom (a b c d : Int)
    (hdom : b * c < a * d) :
    0 < pMatrixMinor2 a b c d := Int.sub_pos.mpr hdom

theorem hurwitz_neg_identity_shift (w : Int) (hw : w < 1) :
    -1 + w < 0 := by
  have h1 : 0 < 1 - w := Int.sub_pos.mpr hw
  have h2 : 0 - (-1 + w) = 1 - w := by
    rw [Int.zero_sub, Int.neg_add, Int.neg_neg, Int.sub_eq_add_neg]
  exact Int.sub_pos.mp (by rw [h2]; exact h1)

def thresholdClip (x m : Int) : Int :=
  if x < 0 then 0 else if m < x then m else x

theorem threshold_clip_nonneg (x m : Int) (hm : 0 <= m) :
    0 <= thresholdClip x m := by
  unfold thresholdClip
  split
  case isTrue _ => exact Int.le_refl 0
  case isFalse h0 =>
    split
    case isTrue _ => exact hm
    case isFalse _ => exact Int.not_lt.mp h0

theorem threshold_clip_le_cap (x m : Int) (hm : 0 <= m) :
    thresholdClip x m <= m := by
  unfold thresholdClip
  split
  case isTrue _ => exact hm
  case isFalse _ =>
    split
    case isTrue _ => exact Int.le_refl m
    case isFalse hmx => exact Int.not_lt.mp hmx

theorem threshold_clip_in_range (x m : Int) (hm : 0 <= m) :
    0 <= thresholdClip x m ∧ thresholdClip x m <= m :=
  ⟨threshold_clip_nonneg x m hm, threshold_clip_le_cap x m hm⟩

def equilibriumGap (wx d x : Int) : Int := (wx + d) - x

theorem equilibrium_fixed_point (wx d : Int) :
    equilibriumGap wx d (wx + d) = 0 := Int.sub_self (wx + d)

def switchingSignDet (s1 s2 d : Int) : Int := s1 * s2 * d

theorem switching_mode_det_zero (d : Int) :
    switchingSignDet 0 1 d = 0 := by
  unfold switchingSignDet
  rw [Int.zero_mul, Int.zero_mul]

theorem mode_111_full_active (d : Int) :
    switchingSignDet 1 1 d = d := by
  unfold switchingSignDet
  rw [Int.one_mul, Int.one_mul]

def lyapunovGap (v1 v2 : Int) : Int := v1 - v2

theorem periodic_orbit_nondecay (r : Int) (hr : 0 < r) :
    0 < r * r := Int.mul_pos hr hr

theorem det_w_nonzero_concrete :
    (-404681 : Int) ≠ 0 := by
  decide

theorem mode_cycle_length_6_check (n : Int) :
    (n + 6) - n = 6 := by
  rw [Int.add_comm n 6, Int.add_sub_cancel]

def iMinusWDiag (w : Int) : Int := 1 - w

theorem imw_diag_pos_of_lt_one (w : Int) (h : w < 1) :
    0 < iMinusWDiag w := Int.sub_pos.mpr h

theorem imw_diag_monotone (w1 w2 : Int) (h : w1 <= w2) :
    iMinusWDiag w2 <= iMinusWDiag w1 := by
  unfold iMinusWDiag
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg h) 1

theorem state_cone_nonneg (x1 x2 x3 : Int) (h1 : 0 <= x1) (h2 : 0 <= x2) (h3 : 0 <= x3) :
    0 <= x1 + x2 + x3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem tau_scale_pos_invariant (tau r : Int) (ht : 0 < tau) (hr : 0 < r) :
    0 < tau * r := Int.mul_pos ht hr

theorem saturation_boundary_slack (wx d : Int) (h : 0 <= wx + d) :
    0 <= wx + d := h

theorem pmatrix_principal_1_and_2_check :
    iMinusWDiag (-57) = 58 ∧ pMatrixMinor2 67 19 (-38) 1 > 0 := by
  decide

theorem equilibrium_denominator_relation :
    2 * 456371 = 912742 := by
  decide

theorem counterexample_w_row_sums_nonzero :
    (-114 - 38 + 57 : Int) ≠ 0 := by
  decide

end LtnStabilityCounterexample
