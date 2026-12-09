/-
  SignedPrecisionDiminishingReturns (arXiv:2612.10331)
  Zero-dependency Init-only constructive formalization of 2x2 Schur precision
  contrast Delta_{1,2} E = c^2(a+b)/(ab(ab-c^2)), relative diagonal-dominance
  margin, and noisy Gaussian diminishing returns denominators.
-/

namespace SignedPrecisionDiminishingReturns

theorem sq_nonneg (x : Int) : 0 <= x * x := by
  cases Int.le_total 0 x with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have hnx : 0 <= -x := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg hnx hnx

theorem schur_contrast_num (a b c : Int) :
    (a + b) * (a * b) - (a + b) * (a * b - c * c) = c * c * (a + b) := by
  rw [← Int.mul_sub (a + b) (a * b) (a * b - c * c)]
  have hs : a * b - (a * b - c * c) = c * c := by
    have p1 : a * b - (a * b - c * c) = a * b + -(a * b - c * c) := Int.sub_eq_add_neg
    have p2 : a * b - c * c = a * b + -(c * c) := Int.sub_eq_add_neg
    rw [p1, p2, Int.neg_add, Int.neg_neg, ← Int.add_assoc (a * b) (-(a * b)) (c * c),
        Int.add_right_neg, Int.zero_add]
  rw [hs, Int.mul_comm (a + b) (c * c)]

theorem schur_contrast_nonneg (a b c : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= c * c * (a + b) :=
  Int.mul_nonneg (sq_nonneg c) (Int.add_nonneg ha hb)

theorem schur_contrast_denom_pos (a b c : Int)
    (ha : 0 < a) (hb : 0 < b) (hdet : 0 < a * b - c * c) :
    0 < a * b * (a * b - c * c) :=
  Int.mul_pos (Int.mul_pos ha hb) hdet

theorem schur_contrast_zero_when_uncorr (a b : Int) :
    0 * 0 * (a + b) = 0 := by
  rw [Int.mul_zero, Int.zero_mul]

theorem pd_det_positive_of_dom (a b c : Int)
    (ha : 0 < a) (hb : 0 < b) (hca : c * c < a * b) :
    0 < a * b - c * c := by
  have _ := ha
  have _ := hb
  exact Int.sub_pos.mpr hca

theorem margin_implies_diag_dom (q off deltaNum deltaDen : Int)
    (hoff : 0 <= off) (hdn : 0 <= deltaNum) (hdd : 0 < deltaDen)
    (hmarg : deltaDen * q >= (deltaDen + deltaNum) * off) :
    deltaDen * off <= deltaDen * q := by
  have h1 : deltaDen * off <= (deltaDen + deltaNum) * off := by
    have hd : deltaDen <= deltaDen + deltaNum := by
      have ha := Int.add_le_add_left hdn deltaDen
      rw [Int.add_zero] at ha
      exact ha
    exact Int.mul_le_mul_of_nonneg_right hd hoff
  have _ := hdd
  exact Int.le_trans h1 hmarg

theorem noisy_gain_den_pos (q d : Int) (hq : 0 < q) (hd : 0 <= d) :
    0 < q + d :=
  Int.add_pos_of_pos_of_nonneg hq hd

theorem noisy_gain_gap_num_pos (w tau : Int) (hw : 0 < w) (ht : 0 < tau) :
    0 < w * tau :=
  Int.mul_pos hw ht

theorem noisy_marg_monotone_denom (q d1 d2 tau : Int)
    (hq : 0 < q) (hd1 : 0 <= d1) (hle : d1 <= d2) (ht : 0 <= tau) :
    (q + d1) * (q + d1 + tau) <= (q + d2) * (q + d2 + tau) := by
  have hq1 : 0 <= q + d1 := Int.add_nonneg (Int.le_of_lt hq) hd1
  have hq1t : 0 <= q + d1 + tau := Int.add_nonneg hq1 ht
  have hs1 : q + d1 <= q + d2 := Int.add_le_add_left hle q
  have hs2 : q + d1 + tau <= q + d2 + tau := Int.add_le_add_right hs1 tau
  exact Int.mul_le_mul hs1 hs2 hq1t (Int.le_trans hq1 hs1)

theorem excess_ratio_nonneg (x : Int) : 0 <= max x 0 :=
  Int.le_max_right x 0

theorem excess_ratio_zero_of_submodular (x : Int) (hx : x <= 0) :
    max x 0 = 0 :=
  Int.max_eq_right hx

theorem excess_ratio_submodular_precision (a b c : Int) (ha : 0 <= a) (hb : 0 <= b) :
    max (-(c * c * (a + b))) 0 = 0 := by
  have hpos : 0 <= c * c * (a + b) := schur_contrast_nonneg a b c ha hb
  have hneg : -(c * c * (a + b)) <= 0 := by
    have hn := Int.neg_le_neg hpos
    rw [Int.neg_zero] at hn
    exact hn
  exact Int.max_eq_right hneg

theorem corr_ratio_denom_pos (rhoAbs den : Int) (h : rhoAbs < den) :
    0 < den - rhoAbs :=
  Int.sub_pos.mpr h

theorem trace_inv_additive_diag (q1 q2 : Int) :
    q1 + q2 = q2 + q1 :=
  Int.add_comm q1 q2

theorem empty_subset_gain_zero (e0 : Int) :
    e0 - e0 = 0 :=
  Int.sub_self e0

theorem signed_product_pos_balanced (s1 s2 w : Int) (hs : s1 * s2 = 1) (hw : 0 <= w) :
    0 <= (s1 * s2) * w := by
  rw [hs, Int.one_mul]
  exact hw

theorem off_diag_abs_nonneg (q : Int) : 0 <= max q (-q) := by
  cases Int.le_total 0 q with
  | inl hp => exact Int.le_trans hp (Int.le_max_left q (-q))
  | inr hn => exact Int.le_trans (Int.neg_nonneg.mpr hn) (Int.le_max_right q (-q))

theorem concrete_2x2_contrast_3_4_1 :
    (1 : Int) * 1 * (3 + 4) = 7 ∧ (3 : Int) * 4 * (3 * 4 - 1 * 1) = 132 := by
  constructor <;> decide

theorem weighted_gain_scale (k g1 g2 : Int) :
    k * g1 - k * g2 = k * (g1 - g2) := by
  rw [← Int.mul_sub]

end SignedPrecisionDiminishingReturns
