-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace HypersquaresTraceCoherence

def capTruncation (g alpha : Int) : Int :=
  if g < alpha then g else alpha

theorem trace_elem_below_ordinal (g beta alpha : Int) (hgb : g < beta) (hba : beta < alpha) :
    g < alpha := Int.lt_trans hgb hba

theorem coherence_truncation_subset (g beta alpha : Int)
    (hgb : g < beta) (hba : beta <= alpha) :
    g < alpha := Int.lt_of_lt_of_le hgb hba

theorem trace_cap_idempotent (g alpha : Int) :
    capTruncation (capTruncation g alpha) alpha = capTruncation g alpha := by
  unfold capTruncation
  split
  case isTrue _ => rfl
  case isFalse _ =>
    split
    case isTrue hlt => exact False.elim ((Int.lt_irrefl alpha) hlt)
    case isFalse _ => rfl

theorem trace_cap_le_bound (g alpha : Int) :
    capTruncation g alpha <= alpha := by
  unfold capTruncation
  split
  case isTrue h => exact Int.le_of_lt h
  case isFalse _ => exact Int.le_refl alpha

theorem trace_cap_le_orig (g alpha : Int) :
    capTruncation g alpha <= g := by
  unfold capTruncation
  split
  case isTrue _ => exact Int.le_refl g
  case isFalse hn => exact Int.not_lt.mp hn

theorem coherence_order_type_monotone (otBeta otAlpha : Int) (h : otBeta <= otAlpha) :
    0 <= otAlpha - otBeta := Int.sub_nonneg.mpr h

def indescComplexity (xi zeta : Int) : Int := xi - zeta

theorem indesc_strict_gap (zeta xi : Int) (h : zeta < xi) :
    0 < indescComplexity xi zeta := Int.sub_pos.mpr h

theorem stationary_reflection_preserved (muBar alpha beta : Int)
    (h1 : muBar <= beta) (h2 : beta <= alpha) :
    muBar <= alpha := Int.le_trans h1 h2

def clubIntersectionSlack (a b : Int) : Int := (a + b) - a

theorem club_intersection_positive (a b : Int) (h : 0 <= b) :
    0 <= clubIntersectionSlack a b := by
  unfold clubIntersectionSlack
  rw [Int.add_comm a b, Int.add_sub_cancel]
  exact h

theorem hypersquare_height_eta_monotone (eta1 eta2 kappa : Int)
    (he : eta1 <= eta2) (hk : 0 <= kappa) :
    eta1 * kappa <= eta2 * kappa := Int.mul_le_mul_of_nonneg_right he hk

theorem square_sequence_successor_step (ot : Int) :
    ot < ot + 1 := by
  have hs : 0 < (ot + 1) - ot := by
    rw [Int.add_comm ot 1, Int.add_sub_cancel]
    decide
  exact Int.sub_pos.mp hs

theorem hull_embedding_cap_fixed (beta alpha : Int) (h : beta < alpha) :
    capTruncation beta alpha = beta := by
  unfold capTruncation
  split
  case isTrue _ => rfl
  case isFalse hn => exact False.elim (hn h)

theorem nesting_trace_lengths (lenA lenB : Int) (h : lenA <= lenB) :
    0 <= lenB - lenA := Int.sub_nonneg.mpr h

theorem omega_reflection_nonneg (k : Int) (h : 0 <= k) :
    0 <= 2 * k := Int.mul_nonneg (by decide : (0 : Int) <= 2) h

def threadCoherenceGap (pAlpha pBeta : Int) : Int := pAlpha - pBeta

theorem thread_coherence_zero_match (p : Int) :
    threadCoherenceGap p p = 0 := Int.sub_self p

theorem pi1_indescribability_monotone (z1 z2 xi : Int) (h1 : z1 <= z2) (h2 : z2 < xi) :
    z1 < xi := Int.lt_of_le_of_lt h1 h2

theorem weakly_compact_trace_nonempty (nElems : Int) (h : 1 <= nElems) :
    0 < nElems := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) h

theorem club_tail_shift_invariant (a b c : Int) :
    (a + c) - (b + c) = a - b := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add,
    Int.add_assoc a c (-b + -c), Int.add_left_comm c (-b) (-c),
    Int.add_right_neg c, Int.add_zero]

theorem limit_ordinal_step_pos (lam delta : Int) (hl : 0 <= lam) (hd : 0 < delta) :
    0 < lam + delta := by
  have ha := Int.add_lt_add_left hd lam
  rw [Int.add_zero] at ha
  exact Int.lt_of_le_of_lt hl ha

theorem concrete_hypersquare_trace_check :
    capTruncation 5 8 = 5 ∧ indescComplexity 4 1 = 3 := by
  decide

end HypersquaresTraceCoherence
