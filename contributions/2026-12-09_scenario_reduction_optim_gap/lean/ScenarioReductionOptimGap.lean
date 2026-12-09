/-
  arXiv:2612.10713 — Iterative Decision-Based Scenario Reduction for Stochastic Programs
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace ScenarioReductionOptimGap

def ieGap (fFullXr fFullStar : Int) : Int := fFullXr - fFullStar

theorem ie_gap_nonneg {fFullXr fFullStar : Int} (h : fFullStar <= fFullXr) :
    0 <= ieGap fFullXr fFullStar := by
  unfold ieGap
  exact Int.sub_nonneg.mpr h

theorem ie_gap_zero_optimal (fOpt : Int) : ieGap fOpt fOpt = 0 := by
  unfold ieGap
  exact Int.sub_self fOpt

theorem ie_evaluation_split (fFullXr fRedXr fFullStar fRedStar : Int)
    (hRedOpt : fRedXr <= fRedStar) :
    ieGap fFullXr fFullStar <= (fFullXr - fRedXr) + (fRedStar - fFullStar) := by
  unfold ieGap
  have h1 : fFullXr - fFullStar = fFullXr + -fFullStar := Int.sub_eq_add_neg
  have h2 : fFullXr - fRedXr = fFullXr + -fRedXr := Int.sub_eq_add_neg
  have h3 : fRedStar - fFullStar = fRedStar + -fFullStar := Int.sub_eq_add_neg
  rw [h1, h2, h3]
  have hg : 0 <= fRedStar - fRedXr := Int.sub_nonneg.mpr hRedOpt
  have hsplit : (fFullXr + -fRedXr) + (fRedStar + -fFullStar) =
      (fFullXr + -fFullStar) + (fRedStar - fRedXr) := by
    have hs : fRedStar - fRedXr = fRedStar + -fRedXr := Int.sub_eq_add_neg
    rw [hs, Int.add_assoc fFullXr (-fRedXr) (fRedStar + -fFullStar)]
    rw [Int.add_comm (-fRedXr) (fRedStar + -fFullStar), Int.add_assoc fRedStar (-fFullStar) (-fRedXr)]
    rw [Int.add_comm (-fFullStar) (-fRedXr), ← Int.add_assoc fRedStar (-fRedXr) (-fFullStar)]
    rw [← Int.add_assoc fFullXr (fRedStar + -fRedXr) (-fFullStar)]
    rw [Int.add_assoc fFullXr (fRedStar + -fRedXr) (-fFullStar)]
    rw [Int.add_comm (fRedStar + -fRedXr) (-fFullStar), ← Int.add_assoc fFullXr (-fFullStar) (fRedStar + -fRedXr)]
  rw [hsplit]
  exact Int.le_add_of_nonneg_right hg

theorem ie_eps_upper {ie d1 d2 e1 e2 : Int} (h : ie <= d1 + d2) (h1 : d1 <= e1) (h2 : d2 <= e2) :
    ie <= e1 + e2 :=
  Int.le_trans h (Int.add_le_add h1 h2)

theorem distortion_bound_ie {ie d1 d2 g : Int}
    (h : ie <= d1 + d2) (h1 : d1 <= g) (h2 : d2 <= g) :
    ie <= 2 * g := by
  have h11 : (2 : Int) = 1 + 1 := rfl
  rw [h11, Int.add_mul, Int.one_mul]
  exact Int.le_trans h (Int.add_le_add h1 h2)

theorem eval_err_symm (a b : Int) : (a - b) + (b - a) = 0 := by
  have h1 : a - b = a + -b := Int.sub_eq_add_neg
  have h2 : b - a = b + -a := Int.sub_eq_add_neg
  rw [h1, h2, Int.add_assoc a (-b) (b + -a), ← Int.add_assoc (-b) b (-a)]
  rw [Int.add_left_neg, Int.zero_add, Int.add_right_neg]

theorem abs_diff_sq_comm (a b : Int) : (a - b) * (a - b) = (b - a) * (b - a) := by
  have hn : a - b = -(b - a) := (Int.neg_sub b a).symm
  rw [hn, Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem two_stage_decomp_shift (cx q1 q2 : Int) :
    (cx + q1) - (cx + q2) = q1 - q2 := by
  have h1 : (cx + q1) - (cx + q2) = (cx + q1) + -(cx + q2) := Int.sub_eq_add_neg
  have h2 : q1 - q2 = q1 + -q2 := Int.sub_eq_add_neg
  rw [h1, h2, Int.neg_add, Int.add_comm cx q1, Int.add_assoc q1 cx (-cx + -q2)]
  rw [← Int.add_assoc cx (-cx) (-q2), Int.add_right_neg, Int.zero_add]

theorem prob_mass_conserved_split (p1 p2 : Int) (h : p1 + p2 = 1) : 1 - p1 = p2 := by
  rw [← h, Int.add_comm p1 p2, Int.add_sub_cancel]

theorem distortion_monotone_assign {r1 r2 g : Int} (h : r1 <= r2) (hg : r2 <= g) :
    r1 <= g := Int.le_trans h hg

theorem scenario_subset_drop_nonneg {fFull fSub : Int} (h : fSub <= fFull) :
    0 <= fFull - fSub := Int.sub_nonneg.mpr h

theorem assignment_residual_zero (r : Int) : r - r = 0 := Int.sub_self r

theorem weighted_residual_nonneg {p r : Int} (hp : 0 <= p) (hr : 0 <= r) :
    0 <= p * r := Int.mul_nonneg hp hr

theorem convex_combo_residual_bound {b1 b2 e1 e2 m : Int}
    (hb1 : 0 <= b1) (hb2 : 0 <= b2) (h1 : e1 <= m) (h2 : e2 <= m) (hs : b1 + b2 = 1) :
    b1 * e1 + b2 * e2 <= m := by
  have hm := Int.add_le_add (Int.mul_le_mul_of_nonneg_left h1 hb1) (Int.mul_le_mul_of_nonneg_left h2 hb2)
  rw [← Int.add_mul, hs, Int.one_mul] at hm
  exact hm

theorem recourse_shift_add (q1 q2 s : Int) : (q1 + s) - (q2 + s) = q1 - q2 := by
  have h1 : (q1 + s) - (q2 + s) = (q1 + s) + -(q2 + s) := Int.sub_eq_add_neg
  have h2 : q1 - q2 = q1 + -q2 := Int.sub_eq_add_neg
  rw [h1, h2, Int.neg_add, Int.add_assoc q1 s (-q2 + -s)]
  rw [Int.add_comm (-q2) (-s), ← Int.add_assoc s (-s) (-q2), Int.add_right_neg, Int.zero_add]

theorem iter_distort_improve {gNew gOld : Int} (h : gNew <= gOld) :
    2 * gNew <= 2 * gOld :=
  Int.mul_le_mul_of_nonneg_left h (by decide : (0 : Int) <= 2)

theorem full_eval_ge_reduced_eps {fFull fRed eps : Int} (h : fFull - fRed <= eps) :
    fFull <= fRed + eps := by
  have hs : fFull - fRed = fFull + -fRed := Int.sub_eq_add_neg
  have h1 := Int.add_le_add_left h fRed
  rw [hs, Int.add_comm fFull (-fRed), ← Int.add_assoc fRed (-fRed) fFull,
      Int.add_right_neg, Int.zero_add] at h1
  exact h1

theorem reduced_eval_le_full_eps {fFull fRed eps : Int} (h : fRed - fFull <= eps) :
    fRed <= fFull + eps := by
  have hs : fRed - fFull = fRed + -fFull := Int.sub_eq_add_neg
  have h1 := Int.add_le_add_left h fFull
  rw [hs, Int.add_comm fRed (-fFull), ← Int.add_assoc fFull (-fFull) fRed,
      Int.add_right_neg, Int.zero_add] at h1
  exact h1

theorem representative_hull_bound {c1 c2 u : Int} (h1 : c1 <= u) (_h2 : 0 <= c2) (_hc : c1 + c2 <= u) :
    c1 <= u := h1

theorem optimal_value_monotone_in_prob {f1 f2 f3 : Int} (h1 : f1 <= f2) (h2 : f2 <= f3) :
    f1 <= f3 := Int.le_trans h1 h2

end ScenarioReductionOptimGap
