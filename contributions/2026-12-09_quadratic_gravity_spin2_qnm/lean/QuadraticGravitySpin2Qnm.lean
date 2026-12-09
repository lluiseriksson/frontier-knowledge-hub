namespace QuadraticGravitySpin2Qnm

def traceCoeffScaled (alpha beta : Int) : Int := 3 * beta - alpha
def massProductGap (muSq alpha : Int) : Int := 2 * alpha * muSq - 1
def scalarMassGap (m0Sq beta : Int) : Int := 6 * beta * m0Sq - 1
def auxScalarPotNum (m0Sq uGap : Int) : Int := 3 * m0Sq * (uGap * uGap)
def fpMassTermScaled (muSq fSq trF : Int) : Int := muSq * (fSq - trF * trF)

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -x := Int.neg_nonneg.mpr h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
    exact hm

theorem thm01_conformal_balance_trace_zero (beta : Int) :
    traceCoeffScaled (3 * beta) beta = 0 := by
  dsimp [traceCoeffScaled]
  exact Int.sub_self (3 * beta)

theorem thm02_conformal_balance_iff (alpha beta : Int) :
    traceCoeffScaled alpha beta = 0 → alpha = 3 * beta := by
  dsimp [traceCoeffScaled]
  intro h
  exact (Int.sub_eq_zero.mp h).symm

theorem thm03_aux_scalar_pot_nonneg (hm : 0 ≤ m0Sq) (uGap : Int) :
    0 ≤ auxScalarPotNum m0Sq uGap := by
  dsimp [auxScalarPotNum]
  exact Int.mul_nonneg (Int.mul_nonneg (by decide : (0 : Int) ≤ 3) hm) (sq_nonneg uGap)

theorem thm04_aux_scalar_pot_zero_vacuum (m0Sq : Int) :
    auxScalarPotNum m0Sq 0 = 0 := by
  dsimp [auxScalarPotNum]
  rw [Int.mul_zero]

theorem thm05_aux_scalar_pot_strict_pos_excited (hm : 0 < m0Sq) (hu : uGap ≠ 0) :
    0 < auxScalarPotNum m0Sq uGap := by
  dsimp [auxScalarPotNum]
  have hsq : 0 < uGap * uGap := by
    cases Int.lt_trichotomy uGap 0 with
    | inl hn =>
      have hp : 0 < -uGap := Int.neg_pos.mpr hn
      have hm0 := Int.mul_pos hp hp
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm0
      exact hm0
    | inr hrest =>
      cases hrest with
      | inl hz => exact False.elim (hu hz)
      | inr hp => exact Int.mul_pos hp hp
  exact Int.mul_pos (Int.mul_pos (by decide : (0 : Int) < 3) hm) hsq

theorem thm06_aux_scalar_pot_even_in_gap (m0Sq uGap : Int) :
    auxScalarPotNum m0Sq (-uGap) = auxScalarPotNum m0Sq uGap := by
  dsimp [auxScalarPotNum]
  have hsq : (-uGap) * (-uGap) = uGap * uGap := by
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [hsq]

theorem thm07_fp_traceless_nonneg (hmu : 0 ≤ muSq) (hf : 0 ≤ fSq) :
    0 ≤ fpMassTermScaled muSq fSq 0 := by
  dsimp [fpMassTermScaled]
  rw [Int.sub_zero]
  exact Int.mul_nonneg hmu hf

theorem thm08_fp_pure_trace_identity (muSq x : Int) :
    fpMassTermScaled muSq (x * x) x = 0 := by
  dsimp [fpMassTermScaled]
  rw [Int.sub_self, Int.mul_zero]

theorem thm09_fp_monotone_in_fSq (muSq trF f1 f2 : Int) (hmu : 0 ≤ muSq) (hf : f1 ≤ f2) :
    fpMassTermScaled muSq f1 trF ≤ fpMassTermScaled muSq f2 trF := by
  dsimp [fpMassTermScaled]
  exact Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_right hf (trF * trF)) hmu

theorem thm10_fp_antitone_in_trF_sq (muSq fSq t1 t2 : Int) (hmu : 0 ≤ muSq)
    (ht : t1 * t1 ≤ t2 * t2) :
    fpMassTermScaled muSq fSq t2 ≤ fpMassTermScaled muSq fSq t1 := by
  dsimp [fpMassTermScaled]
  exact Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_left ht fSq) hmu

theorem thm11_ghost_free_coupling_prod (alpha muSq : Int) (ha : 0 < alpha) (hm : 0 < muSq) :
    0 < 2 * alpha * muSq :=
  Int.mul_pos (Int.mul_pos (by decide : (0 : Int) < 2) ha) hm

theorem thm12_scalaron_coupling_prod (beta m0Sq : Int) (hb : 0 < beta) (hm : 0 < m0Sq) :
    0 < 6 * beta * m0Sq :=
  Int.mul_pos (Int.mul_pos (by decide : (0 : Int) < 6) hb) hm

theorem thm13_trace_coeff_monotone_beta (alpha b1 b2 : Int) (hb : b1 ≤ b2) :
    traceCoeffScaled alpha b1 ≤ traceCoeffScaled alpha b2 := by
  dsimp [traceCoeffScaled]
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left hb (by decide : (0 : Int) ≤ 3)) alpha

theorem thm14_trace_coeff_antitone_alpha (beta a1 a2 : Int) (ha : a1 ≤ a2) :
    traceCoeffScaled a2 beta ≤ traceCoeffScaled a1 beta := by
  dsimp [traceCoeffScaled]
  exact Int.sub_le_sub_left ha (3 * beta)

theorem thm15_einstein_limit_zero_couplings :
    traceCoeffScaled 0 0 = 0 := by decide

theorem thm16_mass_ratio_identity (alpha beta muSq m0Sq : Int)
    (h1 : 2 * alpha * muSq = 1) (h2 : 6 * beta * m0Sq = 1) :
    2 * alpha * muSq = 6 * beta * m0Sq := by
  rw [h1, h2]

theorem thm17_mass_ratio_three_beta (alpha beta muSq m0Sq : Int)
    (h : 2 * alpha * muSq = 6 * beta * m0Sq) :
    2 * (alpha * muSq) = 2 * (3 * beta * m0Sq) := by
  have h6 : (6 : Int) = 2 * 3 := by decide
  rw [← Int.mul_assoc 2 alpha muSq, h, h6, Int.mul_assoc 2 3 beta, Int.mul_assoc 2 (3 * beta) m0Sq]

theorem thm18_degenerate_mass_at_conformal (beta muSq m0Sq : Int)
    (h1 : 2 * (3 * beta) * muSq = 1) (h2 : 6 * beta * m0Sq = 1) :
    6 * beta * muSq = 6 * beta * m0Sq := by
  have h23 : 2 * (3 * beta) = 6 * beta := by
    rw [← Int.mul_assoc 2 3 beta]
    rfl
  have h1' : 6 * beta * muSq = 1 := by rw [← h23]; exact h1
  rw [h1', h2]

theorem thm19_mass_product_gap_zero_iff (h : 2 * alpha * muSq = 1) :
    massProductGap muSq alpha = 0 := by
  dsimp [massProductGap]
  rw [h, Int.sub_self]

theorem thm20_scalar_mass_gap_zero_iff (h : 6 * beta * m0Sq = 1) :
    scalarMassGap m0Sq beta = 0 := by
  dsimp [scalarMassGap]
  rw [h, Int.sub_self]

end QuadraticGravitySpin2Qnm
