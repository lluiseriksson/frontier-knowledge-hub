-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace CumulativeDeadlineTokenBank

def min2 (a b : Int) : Int := if a < b then a else b

def cumDeadline (f m d j l : Int) : Int :=
  min2 (f + (m + 1) * d) (l + j)

theorem prefix_mean_equiv_deadline (t f m d : Int) :
    t - f <= m * d ↔ t <= f + m * d := by
  constructor
  · intro h
    have ha := Int.add_le_add_left h f
    rw [Int.add_comm f (t - f), Int.sub_add_cancel] at ha
    exact ha
  · intro h
    have hs := Int.add_le_add_right h (-f)
    rw [Int.add_assoc f (m * d) (-f), Int.add_comm (m * d) (-f),
      ← Int.add_assoc f (-f) (m * d), Int.add_right_neg f, Int.zero_add] at hs
    rw [Int.sub_eq_add_neg]
    exact hs

theorem prop_bank_lower_bound (f m d j l : Int)
    (hon : f + m * d >= l) (hjd : d <= j) :
    l + d <= cumDeadline f m d j l := by
  unfold cumDeadline min2
  have h1 : l + d <= f + (m + 1) * d := by
    have hr : f + (m + 1) * d = (f + m * d) + d := by
      rw [Int.add_mul m 1 d, Int.one_mul, Int.add_assoc f (m * d) d]
    rw [hr]
    exact Int.add_le_add_right hon d
  have h2 : l + d <= l + j := Int.add_le_add_left hjd l
  split
  · exact h1
  · exact h2

theorem prop_bounded_banking_upper (f m d j l s r : Int) :
    (cumDeadline f m d j l - s - r) - ((l + d) - s - r) <= j - d := by
  have hle : cumDeadline f m d j l <= l + j := by
    unfold cumDeadline min2
    split
    case isTrue h => exact Int.le_of_lt h
    case isFalse _ => exact Int.le_refl (l + j)
  have hc : (cumDeadline f m d j l - s - r) - ((l + d) - s - r) =
      cumDeadline f m d j l - (l + d) := by
    have s1 : ∀ x : Int, (x - s - r) = x + (-s + -r) := by
      intro x
      rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.add_assoc x (-s) (-r)]
    rw [s1 (cumDeadline f m d j l), s1 (l + d), Int.sub_eq_add_neg, Int.neg_add,
      Int.add_assoc (cumDeadline f m d j l) (-s + -r) (-(l + d) + -(-s + -r)),
      Int.add_left_comm (-s + -r) (-(l + d)) (-(-s + -r)),
      Int.add_right_neg (-s + -r), Int.add_zero, ← Int.sub_eq_add_neg]
  rw [hc]
  have hsub := Int.add_le_add_right hle (-(l + d))
  have hr : (l + j) + -(l + d) = j - d := by
    rw [Int.neg_add, Int.add_assoc l j (-l + -d), Int.add_left_comm j (-l) (-d),
      ← Int.add_assoc l (-l) (j + -d), Int.add_right_neg l, Int.zero_add, ← Int.sub_eq_add_neg]
  rw [← Int.sub_eq_add_neg, hr] at hsub
  exact hsub

def bankedBudget (dEff s reserve : Int) : Int := dEff - s - reserve

theorem banked_budget_monotone_in_deadline (d1 d2 s reserve : Int) (h : d1 <= d2) :
    bankedBudget d1 s reserve <= bankedBudget d2 s reserve := by
  unfold bankedBudget
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right (Int.add_le_add_right h (-s)) (-reserve)

theorem banked_budget_antitone_in_reserve (d s r1 r2 : Int) (h : r1 <= r2) :
    bankedBudget d s r2 <= bankedBudget d s r1 := by
  unfold bankedBudget
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg h) (d - s)

theorem deadline_slack_zero_on_boundary (f m d j l : Int) (hj : j = d) (hl : l = f + m * d) :
    cumDeadline f m d j l = l + d := by
  unfold cumDeadline min2
  have h1 : f + (m + 1) * d = (f + m * d) + d := by
    rw [Int.add_mul m 1 d, Int.one_mul, Int.add_assoc f (m * d) d]
  rw [h1, ← hl, ← hj]
  split
  · rfl
  · rfl

theorem schedule_budget_additive_gain (bCum bTok : Int) (h : bTok <= bCum) :
    0 <= bCum - bTok := Int.sub_nonneg.mpr h

def laxity (a f s len th : Int) : Int := a + f - s - len * th

theorem laxity_monotone_in_arrival (a1 a2 f s len th : Int) (h : a1 <= a2) :
    laxity a1 f s len th <= laxity a2 f s len th := by
  unfold laxity
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right (Int.add_le_add_right (Int.add_le_add_right h f) (-s)) (-(len * th))

theorem laxity_antitone_in_len (a f s l1 l2 th : Int) (hl : l1 <= l2) (ht : 0 <= th) :
    laxity a f s l2 th <= laxity a f s l1 th := by
  unfold laxity
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg (Int.mul_le_mul_of_nonneg_right hl ht)) (a + f - s)

theorem reserve_update_step (r eta : Int) (h : 0 <= eta) :
    r <= r + eta := by
  have ha := Int.add_le_add_left h r
  rw [Int.add_zero] at ha
  exact ha

theorem j_ge_d_cap_nonneg (j d : Int) (h : d <= j) :
    0 <= j - d := Int.sub_nonneg.mpr h

theorem cum_deadline_le_upper_j (f m d j l : Int) :
    cumDeadline f m d j l <= l + j := by
  unfold cumDeadline min2
  split
  case isTrue h => exact Int.le_of_lt h
  case isFalse _ => exact Int.le_refl (l + j)

theorem min2_le_left_dl (a b : Int) : min2 a b <= a := by
  unfold min2
  split
  case isTrue _ => exact Int.le_refl a
  case isFalse h => exact Int.not_lt.mp h

theorem min2_le_right_dl (a b : Int) : min2 a b <= b := by
  unfold min2
  split
  case isTrue h => exact Int.le_of_lt h
  case isFalse _ => exact Int.le_refl b

theorem min2_monotone_dl (a1 a2 b1 b2 : Int) (ha : a1 <= a2) (hb : b1 <= b2) :
    min2 a1 b1 <= min2 a2 b2 := by
  have mbot : ∀ c x y : Int, c <= x -> c <= y -> c <= min2 x y := by
    intro c x y hx hy
    unfold min2
    split
    · exact hx
    · exact hy
  exact mbot (min2 a1 b1) a2 b2
    (Int.le_trans (min2_le_left_dl a1 b1) ha)
    (Int.le_trans (min2_le_right_dl a1 b1) hb)

theorem active_prefix_count_nonneg (m : Int) (h : 0 <= m) :
    0 <= m + 1 := Int.add_nonneg h (by decide : (0 : Int) <= 1)

theorem token_rate_period_product (m d : Int) (hm : 0 < m) (hd : 0 < d) :
    0 < m * d := Int.mul_pos hm hd

theorem zero_reserve_budget_reduces (dEff s : Int) :
    bankedBudget dEff s 0 = dEff - s := by
  unfold bankedBudget
  exact Int.sub_zero (dEff - s)

theorem deadline_window_shift_invariance (f m d delta : Int) :
    ((f + delta) + m * d) - delta = f + m * d := by
  rw [Int.add_assoc f delta (m * d), Int.add_comm delta (m * d),
    ← Int.add_assoc f (m * d) delta, Int.add_sub_cancel]

theorem concrete_token_bank_check :
    cumDeadline 0 1 5 12 2 = 10 ∧ bankedBudget 10 2 1 = 7 := by
  decide

end CumulativeDeadlineTokenBank
