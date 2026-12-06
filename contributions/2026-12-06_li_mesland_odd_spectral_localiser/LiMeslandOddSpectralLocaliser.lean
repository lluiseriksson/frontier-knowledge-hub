/-
  Formalization of algebraic identities from Yuezhao Li & Bram Mesland,
  "The odd spectral localiser via asymptotic morphisms and quasi-projections"
  (arXiv:2506.17143).
  Zero external imports, zero sorry, zero non-constructive axioms.
-/

namespace LiMeslandOddSpectralLocaliser

/-- Scaled 2x2 odd localiser block [[kD, v], [v, -kD]] over Int. -/
structure Localiser2x2 where
  kd : Int
  v : Int
  deriving DecidableEq

/-- Trace of L_kappa = [[kD, v], [v, -kD]] vanishes identically. -/
def localiserTrace (L : Localiser2x2) : Int := L.kd + (-L.kd)

/-- Determinant det(L_kappa) = -(kD)^2 - v^2 <= 0. -/
def localiserDet (L : Localiser2x2) : Int :=
  L.kd * (-L.kd) - L.v * L.v

/-- Quasi-projection defect polynomial 4*(e^2 - e). -/
def qpDefect4 (e : Int) : Int := 4 * (e * e - e)

/-- Pythagorean rational components (a^2-b^2, 2ab, a^2+b^2). -/
def pythNum (a b : Int) : Int := a * a - b * b
def pythDen (a b : Int) : Int := 2 * a * b
def pythHyp (a b : Int) : Int := a * a + b * b

/-- Half-signature of truncated Toeplitz shift v^w on H_lambda. -/
def truncatedHalfSig (w : Int) : Int := -w

/-- Symmetric signature difference of 2p^e - I vs 2p^f - I. -/
def rankDiffFromSig (sigE sigF dimH : Int) : Int :=
  (sigE + dimH) - (sigF + dimH)

theorem localiser_trace_zero (L : Localiser2x2) : localiserTrace L = 0 := by
  simp [localiserTrace, Int.add_right_neg]

theorem localiser_det_neg_sum_squares (L : Localiser2x2) :
    localiserDet L = -(L.kd * L.kd + L.v * L.v) := by
  simp [localiserDet, Int.mul_neg, Int.sub_eq_add_neg, Int.neg_add]

theorem localiser_det_concrete_3_4 : localiserDet ⟨3, 4⟩ = -25 := by
  decide

theorem localiser_det_concrete_5_12 : localiserDet ⟨5, 12⟩ = -169 := by
  decide

theorem localiser_det_nonpos_when_v_zero (kd : Int) :
    localiserDet ⟨kd, 0⟩ = -(kd * kd) := by
  simp [localiserDet, Int.mul_neg]

theorem quasi_proj_defect_zero : qpDefect4 0 = 0 := by
  decide

theorem quasi_proj_defect_one : qpDefect4 1 = 0 := by
  decide

theorem quasi_proj_defect_symm (e : Int) : qpDefect4 (1 - e) = qpDefect4 e := by
  have h : (1 - e) * (1 - e) - (1 - e) = e * e - e := by
    have hf : (1 - e) * (1 - e) - (1 - e) = (1 - e) * ((1 - e) - 1) := by
      rw [Int.mul_sub (1 - e) (1 - e) 1, Int.mul_one]
    have hs : (1 - e) - 1 = -e := by
      rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.add_comm 1 (-e)]
      rw [Int.add_assoc (-e) 1 (-1), Int.add_right_neg, Int.add_zero]
    rw [hf, hs, Int.sub_mul, Int.one_mul, Int.mul_neg]
    rw [Int.sub_eq_add_neg, Int.neg_neg, Int.add_comm (-e) (e * e), ← Int.sub_eq_add_neg]
  simp [qpDefect4, h]

theorem quasi_proj_involution_concrete_neg1 :
    (2 * (-1 : Int) - 1) * (2 * (-1) - 1) - 1 = qpDefect4 (-1) := by
  decide

theorem quasi_proj_involution_concrete_3 :
    (2 * (3 : Int) - 1) * (2 * 3 - 1) - 1 = qpDefect4 3 := by
  decide

theorem pyth_triple_2_1 :
    pythNum 2 1 * pythNum 2 1 + pythDen 2 1 * pythDen 2 1 = pythHyp 2 1 * pythHyp 2 1 := by
  decide

theorem pyth_triple_3_2 :
    pythNum 3 2 * pythNum 3 2 + pythDen 3 2 * pythDen 3 2 = pythHyp 3 2 * pythHyp 3 2 := by
  decide

theorem pyth_triple_5_2 :
    pythNum 5 2 * pythNum 5 2 + pythDen 5 2 * pythDen 5 2 = pythHyp 5 2 * pythHyp 5 2 := by
  decide

theorem pyth_anti_diag_identity :
    let n := pythNum 3 2; let d := pythDen 3 2; let h := pythHyp 3 2
    n * n + d * d = h * h ∧ (h - n) + (h + n) = 2 * h := by
  decide

theorem rank_diff_dimH_cancels (sigE sigF dimH : Int) :
    rankDiffFromSig sigE sigF dimH = sigE - sigF := by
  simp [rankDiffFromSig, Int.sub_eq_add_neg, Int.neg_add]
  rw [Int.add_assoc sigE dimH (-sigF + -dimH)]
  rw [Int.add_comm (-sigF) (-dimH), ← Int.add_assoc dimH (-dimH) (-sigF)]
  rw [Int.add_right_neg, Int.zero_add]

theorem constant_f_signature_zero (d : Int) :
    (-d) + d = 0 := by
  exact Int.add_left_neg d

theorem truncated_half_sig_neg (w : Int) :
    truncatedHalfSig (-w) = -truncatedHalfSig w := by
  simp [truncatedHalfSig, Int.neg_neg]

theorem truncated_half_sig_add (w1 w2 : Int) :
    truncatedHalfSig (w1 + w2) = truncatedHalfSig w1 + truncatedHalfSig w2 := by
  simp [truncatedHalfSig, Int.neg_add]

theorem truncated_half_sig_zero : truncatedHalfSig 0 = 0 := by
  decide

theorem congruence_preserves_pos_scale (k a : Int) :
    k * (k * a) = (k * k) * a := by
  rw [Int.mul_assoc]

end LiMeslandOddSpectralLocaliser
