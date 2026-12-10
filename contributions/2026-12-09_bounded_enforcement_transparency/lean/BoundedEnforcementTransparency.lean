-- BoundedEnforcementTransparency.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.10028

namespace BoundedEnforcementTransparency

def bayesDenom2 (p0 p1 l0 l1 : Int) : Int := p0 * l0 + p1 * l1

def expectedEnfNum (alpha P : Int) : Int := alpha * P

def deterrenceGap (uClean uMis : Int) : Int := uClean - uMis

def actionCellNonration (rSize mSize : Int) : Prop := rSize <= mSize

theorem bayesDenom2_nonneg (p0 p1 l0 l1 : Int)
    (hp0 : 0 <= p0) (hp1 : 0 <= p1) (hl0 : 0 <= l0) (hl1 : 0 <= l1) :
    0 <= bayesDenom2 p0 p1 l0 l1 :=
  Int.add_nonneg (Int.mul_nonneg hp0 hl0) (Int.mul_nonneg hp1 hl1)

theorem bayesDenom2_ge_term0 (p0 p1 l0 l1 : Int) (hp1 : 0 <= p1) (hl1 : 0 <= l1) :
    p0 * l0 <= bayesDenom2 p0 p1 l0 l1 := by
  dsimp [bayesDenom2]
  have ha := Int.add_le_add_left (Int.mul_nonneg hp1 hl1) (p0 * l0)
  rwa [Int.add_zero] at ha

theorem bayes_zero_likelihood_annihilates (p0 p1 l1 : Int) (hp1 : 0 <= p1) (hl1 : 0 <= l1) :
    p0 * 0 = 0 ∧ 0 <= bayesDenom2 p0 p1 0 l1 := by
  dsimp [bayesDenom2]
  rw [Int.mul_zero, Int.zero_add]
  exact ⟨rfl, Int.mul_nonneg hp1 hl1⟩

theorem bayes_uniform_likelihood_preserves_ratio (p0 p1 l : Int) :
    p0 * l + p1 * l = (p0 + p1) * l :=
  (Int.add_mul p0 p1 l).symm

theorem bayes_posterior_sum_cleared (p0 p1 l0 l1 : Int) :
    p0 * l0 + p1 * l1 = bayesDenom2 p0 p1 l0 l1 := rfl

theorem expectedEnf_nonneg (alpha p : Int) (ha : 0 <= alpha) (hp : 0 <= p) :
    0 <= expectedEnfNum alpha p :=
  Int.mul_nonneg ha hp

theorem expectedEnf_le_penalty (alpha d P : Int)
    (ha0 : 0 <= alpha) (had : alpha <= d) (hp : 0 <= P) :
    expectedEnfNum alpha P <= expectedEnfNum d P := by
  dsimp [expectedEnfNum]
  have _ : 0 <= alpha := ha0
  exact Int.mul_le_mul_of_nonneg_right had hp

theorem expectedEnf_le_cap (alpha d P Pbar : Int)
    (ha0 : 0 <= alpha) (had : alpha <= d) (hp0 : 0 <= P) (hpp : P <= Pbar) (hd0 : 0 <= d) :
    expectedEnfNum alpha P <= expectedEnfNum d Pbar :=
  Int.le_trans (expectedEnf_le_penalty alpha d P ha0 had hp0)
    (Int.mul_le_mul_of_nonneg_left hpp hd0)

theorem expectedEnf_zero_prob (P : Int) : expectedEnfNum 0 P = 0 :=
  Int.zero_mul P

theorem expectedEnf_full_prob (P : Int) : expectedEnfNum 1 P = P :=
  Int.one_mul P

theorem expectedEnf_monotone_penalty (alpha P1 P2 : Int) (ha : 0 <= alpha) (hp : P1 <= P2) :
    expectedEnfNum alpha P1 <= expectedEnfNum alpha P2 :=
  Int.mul_le_mul_of_nonneg_left hp ha

theorem deterrence_strict_gap_pos (uClean uMis : Int) (h : uMis < uClean) :
    0 < deterrenceGap uClean uMis :=
  Int.sub_pos.mpr h

theorem deterrence_min_gt_max (uc1 uc2 um1 um2 : Int)
    (hc1 : uc1 <= uc2) (hm1 : um1 <= um2) (hsep : um2 < uc1) :
    um1 < uc2 :=
  Int.lt_of_le_of_lt hm1 (Int.lt_of_lt_of_le hsep hc1)

theorem actionCellNonration_trans (r m n : Int)
    (h1 : actionCellNonration r m) (h2 : actionCellNonration m n) :
    actionCellNonration r n :=
  Int.le_trans h1 h2

theorem actionCellNonration_refl (r : Int) : actionCellNonration r r :=
  Int.le_refl r

theorem full_deterrence_penalty_bound (cMax Pbar : Int) (hc : 0 <= cMax) (hp : 0 <= Pbar) :
    0 <= cMax + Pbar :=
  Int.add_nonneg hc hp

theorem welfare_cost_difference (wFull wBounded : Int) (hle : wBounded <= wFull) :
    0 <= wFull - wBounded :=
  Int.sub_nonneg.mpr hle

theorem transparency_strictly_better_margin (uClean uMis eps : Int) (h : uMis < uClean) (he : 0 <= eps) :
    0 < deterrenceGap (uClean + eps) uMis := by
  dsimp [deterrenceGap]
  have hs := Int.sub_pos.mpr h
  have hdiff : uClean + eps - uMis = (uClean - uMis) + eps := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    ac_rfl
  rw [hdiff]
  exact Int.add_pos_of_pos_of_nonneg hs he

theorem penalty_cap_pos (Pbar : Int) (hp : 0 < Pbar) : 0 <= Pbar :=
  Int.le_of_lt hp

theorem enforcement_slack_nonneg (Pbar P : Int) (h : P <= Pbar) :
    0 <= Pbar - P :=
  Int.sub_nonneg.mpr h

end BoundedEnforcementTransparency
