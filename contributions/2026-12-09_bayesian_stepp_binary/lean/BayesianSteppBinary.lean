-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace BayesianSteppBinary

def overlapRatioNum (ell : Int) : Int := ell - 1

theorem overlap_ratio_nonneg (ell : Int) (h : 2 <= ell) :
    0 <= overlapRatioNum ell :=
  Int.sub_nonneg.mpr (Int.le_trans (by decide : (1 : Int) <= 2) h)

theorem overlap_ratio_lt_denom (ell : Int) :
    overlapRatioNum ell < ell := by
  unfold overlapRatioNum
  have h1 : 0 < ell - (ell - 1) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg,
      ← Int.add_assoc, Int.add_right_neg, Int.zero_add]
    decide
  exact Int.sub_pos.mp h1

theorem overlap_monotone_in_l (l1 l2 : Int) (h : l1 <= l2) :
    overlapRatioNum l1 <= overlapRatioNum l2 := by
  unfold overlapRatioNum
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right h (-1)

def betaMeanNum (lam y : Int) : Int := lam + y

def betaMeanDen (lam n : Int) : Int := 2 * lam + n

theorem beta_mean_bounded_zero_one (lam y n : Int)
    (hl : 0 <= lam) (hy0 : 0 <= y) (hyn : y <= n) :
    0 <= betaMeanNum lam y ∧ betaMeanNum lam y <= betaMeanDen lam n := by
  unfold betaMeanNum betaMeanDen
  constructor
  · exact Int.add_nonneg hl hy0
  · rw [Int.two_mul lam, Int.add_assoc lam lam n]
    have hlam_n : y <= lam + n := by
      have hz := Int.add_le_add_right hl n
      rw [Int.zero_add] at hz
      exact Int.le_trans hyn hz
    exact Int.add_le_add_left hlam_n lam

theorem beta_prior_midpoint_empty (lam : Int) :
    2 * betaMeanNum lam 0 = betaMeanDen lam 0 := by
  unfold betaMeanNum betaMeanDen
  rw [Int.add_zero, Int.add_zero]

theorem beta_posterior_denom_additive (lam n1 n2 : Int) :
    betaMeanDen lam (n1 + n2) = betaMeanDen lam n1 + n2 := by
  unfold betaMeanDen
  exact (Int.add_assoc (2 * lam) n1 n2).symm

def steppDelta (p1 p0 : Int) : Int := p1 - p0

theorem delta_bounded_abs (p1 p0 cap : Int)
    (h10 : 0 <= p1) (h1c : p1 <= cap) (h00 : 0 <= p0) (h0c : p0 <= cap) :
    -cap <= steppDelta p1 p0 ∧ steppDelta p1 p0 <= cap := by
  unfold steppDelta
  constructor
  · rw [Int.sub_eq_add_neg]
    have hlow := Int.add_le_add h10 (Int.neg_le_neg h0c)
    rw [Int.zero_add] at hlow
    exact hlow
  · rw [Int.sub_eq_add_neg]
    have hhi := Int.add_le_add h1c (Int.neg_nonpos_of_nonneg h00)
    rw [Int.add_zero] at hhi
    exact hhi

theorem stepp_reconstruction_linearity (w1 w2 p11 p12 p01 p02 : Int) :
    (w1 * p11 + w2 * p12) - (w1 * p01 + w2 * p02) =
      w1 * steppDelta p11 p01 + w2 * steppDelta p12 p02 := by
  unfold steppDelta
  rw [Int.mul_sub, Int.mul_sub]
  have h1 : (w1 * p11 + w2 * p12) - (w1 * p01 + w2 * p02) =
      (w1 * p11 + w2 * p12) + -(w1 * p01 + w2 * p02) := Int.sub_eq_add_neg
  have h2 : w1 * p11 - w1 * p01 = w1 * p11 + -(w1 * p01) := Int.sub_eq_add_neg
  have h3 : w2 * p12 - w2 * p02 = w2 * p12 + -(w2 * p02) := Int.sub_eq_add_neg
  rw [h1, h2, h3, Int.neg_add]
  simp only [Int.add_assoc, Int.add_left_comm]

def centeredStat (dj dAll : Int) : Int := dj - dAll

theorem centered_stat_zero_uniform (dAll : Int) :
    centeredStat dAll dAll = 0 := Int.sub_self dAll

theorem centered_stat_shift_invariant (dj dAll c : Int) :
    centeredStat (dj + c) (dAll + c) = centeredStat dj dAll := by
  unfold centeredStat
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add,
    Int.add_assoc dj c (-dAll + -c), Int.add_left_comm c (-dAll) (-c),
    Int.add_right_neg c, Int.add_zero]

theorem centered_stat_antisymmetric (d1 d2 : Int) :
    centeredStat d1 d2 = -(centeredStat d2 d1) := by
  unfold centeredStat
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem convex_combo_monotone_in_effect (w1 w2 d1 d1p d2 : Int)
    (hw1 : 0 <= w1) (hd : d1 <= d1p) :
    w1 * d1 + w2 * d2 <= w1 * d1p + w2 * d2 :=
  Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hd hw1) (w2 * d2)

theorem zero_treatment_contrast (p : Int) :
    steppDelta p p = 0 := Int.sub_self p

theorem posterior_successes_plus_failures (lam y n : Int) :
    (lam + y) + (lam + (n - y)) = betaMeanDen lam n := by
  unfold betaMeanDen
  rw [Int.sub_eq_add_neg, ← Int.add_assoc (lam + y) lam (n + -y),
    Int.add_assoc lam y lam, Int.add_comm y lam, ← Int.add_assoc lam lam y,
    Int.add_assoc (lam + lam) y (n + -y), Int.add_left_comm y n (-y),
    Int.add_right_neg y, Int.add_zero, ← Int.two_mul lam]

theorem stepp_weighted_mean_scale (w1 w2 d1 d2 k : Int) :
    k * (w1 * d1 + w2 * d2) = w1 * (k * d1) + w2 * (k * d2) := by
  rw [Int.mul_add, Int.mul_left_comm k w1 d1, Int.mul_left_comm k w2 d2]

theorem treatment_monotone_in_p1 (p1a p1b p0 : Int) (h : p1a <= p1b) :
    steppDelta p1a p0 <= steppDelta p1b p0 := by
  unfold steppDelta
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right h (-p0)

theorem treatment_antitone_in_p0 (p1 p0a p0b : Int) (h : p0a <= p0b) :
    steppDelta p1 p0b <= steppDelta p1 p0a := by
  unfold steppDelta
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg h) p1

theorem stepp_two_subpops_avg (d1 d2 : Int) (h1 : 0 <= d1) (h2 : 0 <= d2) :
    0 <= d1 + d2 := Int.add_nonneg h1 h2

theorem posterior_n_pos_strict (lam n : Int) (hl : 0 <= lam) (hn : 0 < n) :
    0 < betaMeanDen lam n := by
  unfold betaMeanDen
  have h2l : 0 <= 2 * lam := Int.mul_nonneg (by decide : (0 : Int) <= 2) hl
  have hlt := Int.add_lt_add_left hn (2 * lam)
  rw [Int.add_zero] at hlt
  exact Int.lt_of_le_of_lt h2l hlt

theorem concrete_stepp_overlap_l4 :
    overlapRatioNum 4 = 3 ∧ betaMeanNum 1 5 = 6 := by
  decide

end BayesianSteppBinary
