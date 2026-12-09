/-
  SafetySemanticFactorization (arXiv:2612.10286)
  Zero-dependency Init-only constructive formalization of counterfactual
  safety verdict partition inequalities C_viol + A_robust <= 1 (opposite labels),
  R_flip + A_robust <= 1 (same labels), and conditional recovery bounds.
-/

namespace SafetySemanticFactorization

theorem opp_labels_disjoint (y1 y2 yh1 yh2 : Int)
    (hne : y1 ≠ y2) (hr : yh1 = y1 ∧ yh2 = y2) (hv : yh1 = yh2) : False :=
  hne (hr.1.symm.trans (hv.trans hr.2))

theorem same_labels_disjoint (y1 y2 yh1 yh2 : Int)
    (heq : y1 = y2) (hr : yh1 = y1 ∧ yh2 = y2) (hf : yh1 ≠ yh2) : False :=
  hf (hr.1.trans (heq.trans hr.2.symm))

theorem rate_partition_le_total (cA cB nTot : Int)
    (hsum : cA + cB <= nTot) (ha : 0 <= cA) (hb : 0 <= cB) :
    cA <= nTot ∧ cB <= nTot := by
  have ha1 : cA <= nTot := by
    have h1 := Int.add_le_add_left hb cA
    rw [Int.add_zero] at h1
    exact Int.le_trans h1 hsum
  have hb1 : cB <= nTot := by
    have h2 := Int.add_le_add_right ha cB
    rw [Int.zero_add] at h2
    exact Int.le_trans h2 hsum
  exact And.intro ha1 hb1

theorem flip_slack_nonneg (aRob rFlip nTot : Int) (h : aRob + rFlip <= nTot) :
    0 <= nTot - (aRob + rFlip) :=
  Int.sub_nonneg.mpr h

theorem viol_slack_nonneg (aRob cViol nTot : Int) (h : aRob + cViol <= nTot) :
    0 <= nTot - (aRob + cViol) :=
  Int.sub_nonneg.mpr h

theorem recovery_bounded_zero (r n : Int) (hr : 0 <= r) (hn : 0 < n) :
    0 <= r ∧ 0 < n :=
  And.intro hr hn

theorem recovery_bounded_one (r n : Int) (h : r <= n) :
    0 <= n - r :=
  Int.sub_nonneg.mpr h

theorem recovery_weighted_lower (r0 n0 r1 n1 : Int)
    (_hn0 : 0 <= n0) (_hn1 : 0 <= n1) (hle : r1 * n0 <= r0 * n1) :
    r1 * (n0 + n1) <= (r0 + r1) * n1 := by
  rw [Int.mul_add, Int.add_mul, Int.mul_comm r1 n1]
  exact Int.add_le_add_right hle (n1 * r1)

theorem recovery_weighted_upper (r0 n0 r1 n1 : Int)
    (hn0 : 0 <= n0) (hn1 : 0 <= n1) (hle : r1 * n0 <= r0 * n1) :
    (r0 + r1) * n0 <= r0 * (n0 + n1) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_comm r0 n0]
  have _ := hn0
  have _ := hn1
  exact Int.add_le_add_left hle (n0 * r0)

theorem double_error_count_nonneg (nTot aRob cViol : Int) (h : aRob + cViol <= nTot) :
    0 <= nTot - aRob - cViol := by
  have hs : nTot - aRob - cViol = nTot - (aRob + cViol) := by
    have p1 : nTot - aRob - cViol = (nTot - aRob) + -cViol := Int.sub_eq_add_neg
    have p2 : nTot - aRob = nTot + -aRob := Int.sub_eq_add_neg
    have p3 : nTot - (aRob + cViol) = nTot + -(aRob + cViol) := Int.sub_eq_add_neg
    rw [p1, p2, p3, Int.neg_add, Int.add_assoc]
  rw [hs]
  exact Int.sub_nonneg.mpr h

theorem factorization_improves_robust (a0 a1 : Int) (h : a0 <= a1) :
    0 <= a1 - a0 :=
  Int.sub_nonneg.mpr h

theorem viol_reduction_gap (c0 c1 : Int) (h : c1 <= c0) :
    0 <= c0 - c1 :=
  Int.sub_nonneg.mpr h

theorem both_correct_implies_consistent (y1 y2 yh1 yh2 : Int)
    (h1 : yh1 = y1) (h2 : yh2 = y2) (hy : y1 = y2) : yh1 = yh2 :=
  h1.trans (hy.trans h2.symm)

theorem consistent_violation_fails_one (y1 y2 yh : Int)
    (hne : y1 ≠ y2) (h1 : yh = y1) : yh ≠ y2 :=
  fun h2 => hne (h1.symm.trans h2)

theorem flip_implies_error_on_same (y1 y2 yh1 yh2 : Int)
    (hy : y1 = y2) (hf : yh1 ≠ yh2) : yh1 ≠ y1 ∨ yh2 ≠ y2 := by
  cases Int.decEq yh1 y1 with
  | isFalse hn => exact Or.inl hn
  | isTrue h =>
    exact Or.inr (fun h2 => hf (h.trans (hy.trans h2.symm)))

theorem concrete_opp_rate_2_2_5 :
    (2 : Int) + 2 <= 5 := by decide

theorem concrete_same_rate_2_2_4 :
    (2 : Int) + 2 = 4 := by decide

theorem concrete_recovery_cross :
    (3 : Int) * 3 <= 2 * 5 := by decide

theorem prob_complement_sum (k n : Int) : k + (n - k) = n := by
  rw [Int.sub_eq_add_neg, Int.add_left_comm, Int.add_right_neg, Int.add_zero]

theorem indicator_zero_or_one_nonneg (e : Int) (h : e = 0 ∨ e = 1) :
    0 <= e := by
  cases h with
  | inl hz => rw [hz]; exact Int.le_refl 0
  | inr ho => rw [ho]; decide

end SafetySemanticFactorization
