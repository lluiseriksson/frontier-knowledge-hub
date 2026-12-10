namespace CrystalDistincta

theorem sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -x := by
      have ht := Int.add_le_add_right h (-x)
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-x) * (-x) = x * x := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem mmd_linear_kernel_identity (mp mq : Int) :
    mp * mp + mq * mq - 2 * (mp * mq) = (mp - mq) * (mp - mq) := by
  have hL : mp * mp + mq * mq - 2 * (mp * mq) =
      mp * mp + mq * mq + (-(mp * mq) + -(mp * mq)) := by
    simp only [Int.sub_eq_add_neg, Int.two_mul, Int.neg_add]
  have hR : (mp - mq) * (mp - mq) =
      mp * mp + mq * mq + (-(mp * mq) + -(mp * mq)) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
    simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    ac_rfl
  rw [hL, hR]

theorem mmd_sq_nonneg (mp mq w : Int) (hw : 0 <= w) :
    0 <= w * (mp * mp + mq * mq - 2 * (mp * mq)) := by
  rw [mmd_linear_kernel_identity]
  exact Int.mul_nonneg hw (sq_nonneg _)

theorem weighted_physical_kernel_nonneg (w1 k1 w2 k2 : Int)
    (hw1 : 0 <= w1) (hk1 : 0 <= k1) (hw2 : 0 <= w2) (hk2 : 0 <= k2) :
    0 <= w1 * k1 + w2 * k2 :=
  Int.add_nonneg (Int.mul_nonneg hw1 hk1) (Int.mul_nonneg hw2 hk2)

theorem rate_product_monotone_bound (rPre rPost : Int)
    (h1 : 0 <= rPre) (h1b : rPre <= 1) (h2 : 0 <= rPost) (h2b : rPost <= 1) :
    0 <= rPre * rPost ∧ rPre * rPost <= 1 := by
  constructor
  · exact Int.mul_nonneg h1 h2
  · have ha : rPre * rPost <= 1 * rPost := Int.mul_le_mul_of_nonneg_right h1b h2
    rw [Int.one_mul] at ha
    exact Int.le_trans ha h2b

theorem fidelity_complement_unit (mmdClipped : Int)
    (h0 : 0 <= mmdClipped) (h1 : mmdClipped <= 1) :
    0 <= 1 - mmdClipped ∧ 1 - mmdClipped <= 1 := by
  constructor
  · exact Int.sub_nonneg_of_le h1
  · apply Int.le_of_sub_nonneg
    have hd : 1 - (1 - mmdClipped) = mmdClipped + (1 + -1) := by
      simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
      ac_rfl
    rw [hd, Int.add_right_neg, Int.add_zero]
    exact h0

theorem collapse_mixture_sum_weights (piVal f l : Int)
    (h0 : 0 <= piVal) (h1 : piVal <= 1) (hf : 0 <= f) (hl : 0 <= l) :
    0 <= (1 - piVal) * f + piVal * l :=
  Int.add_nonneg (Int.mul_nonneg (Int.sub_nonneg_of_le h1) hf) (Int.mul_nonneg h0 hl)

theorem pi_from_target_cleared (pi2 omf : Int)
    (h : 19 * pi2 = 20 * omf) :
    20 * omf - 19 * pi2 = 0 := by
  rw [h, Int.sub_self]

theorem energy_above_hull_nonneg (eMlip nAt eHull : Int)
    (h : nAt * eHull <= eMlip) :
    0 <= eMlip - nAt * eHull :=
  Int.sub_nonneg_of_le h

theorem rate_agreement_gap_nonneg (beta gam : Int) :
    0 <= (beta - gam) * (beta - gam) :=
  sq_nonneg (beta - gam)

theorem kernel_self_inner_nonneg (z : Int) :
    0 <= z * z :=
  sq_nonneg z

theorem discovery_novelty_disjoint_split (novel dup total : Nat)
    (h : novel + dup = total) :
    novel <= total := by
  rw [← h]
  exact Nat.le_add_right novel dup

theorem stability_window_monotonicity (s600 s300 s50 : Int)
    (h1 : s600 <= s300) (h2 : s300 <= s50) :
    s600 <= s50 :=
  Int.le_trans h1 h2

theorem hull_threshold_strict_order : (0 : Nat) < 1 :=
  Nat.zero_lt_one

theorem panel_cardinality_six : (1 : Nat) + 3 + 2 = 6 := rfl

theorem mixture_zero_collapses_foundation (f l : Int) :
    (1 - 0) * f + 0 * l = f := by
  rw [Int.sub_zero, Int.one_mul, Int.zero_mul, Int.add_zero]

theorem mixture_one_collapses_local (f l : Int) :
    (1 - 1) * f + 1 * l = l := by
  rw [Int.sub_self, Int.zero_mul, Int.zero_add, Int.one_mul]

theorem valid_novel_rate_bound (v nTot : Nat) (h : v <= nTot) :
    nTot - v + v = nTot :=
  Nat.sub_add_cancel h

theorem metric_separation_nonneg (mDist mDisc : Int)
    (h1 : 0 <= mDist) (h2 : 0 <= mDisc) :
    0 <= mDist + mDisc :=
  Int.add_nonneg h1 h2

theorem gaussian_bandwidth_pos_sq (ell : Int) (h : 0 < ell) :
    0 < 2 * (ell * ell) :=
  Int.mul_pos (Int.le.intro 1 rfl) (Int.mul_pos h h)

end CrystalDistincta
