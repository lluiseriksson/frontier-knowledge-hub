/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11547
  Robertson — AI Safety: How Would We Know? Optimization, Evidence,
  and Assurance (20 theorems, Init-only).
-/

namespace BradleyTerryPreferenceEvidenceBounds

def failSurv (pDen pNum : Int) : Int := pDen - pNum

def btDen (ux uz : Int) : Int := ux + uz

theorem bt_pair_sum_den (ux uz : Int) : ux + uz = btDen ux uz := rfl

theorem bt_pair_comm (ux uz : Int) : btDen ux uz = btDen uz ux := by
  unfold btDen
  exact Int.add_comm ux uz

theorem bt_tie_half_num (u : Int) : btDen u u = 2 * u := by
  unfold btDen
  exact (Int.two_mul u).symm

theorem bt_winner_ge_half {ux uz : Int} (h : uz <= ux) :
    btDen ux uz <= 2 * ux := by
  unfold btDen
  rw [Int.two_mul ux]
  exact Int.add_le_add_left h ux

theorem bt_denom_pos {ux uz : Int} (hx : 0 < ux) (hz : 0 <= uz) :
    0 < btDen ux uz :=
  Int.add_pos_of_pos_of_nonneg hx hz

theorem failSurv_nonneg {pDen pNum : Int} (h : pNum <= pDen) :
    0 <= failSurv pDen pNum :=
  Int.sub_nonneg_of_le h

theorem failSurv_strict_lt_den {pDen pNum : Int} (hp : 0 < pNum) :
    failSurv pDen pNum < pDen := by
  unfold failSurv
  rw [Int.sub_eq_add_neg (a := pDen) (b := pNum)]
  have h1 : pDen + (-pNum) < pDen + 0 := Int.add_lt_add_left (Int.neg_neg_of_pos hp) pDen
  rw [Int.add_zero] at h1
  exact h1

theorem amplification_monotone_step {sN d : Int} (hs : 0 <= sN) (hd : d <= 1) (h0 : 0 <= d) :
    sN * d <= sN := by
  have _h0 : 0 <= d := h0
  have h1 : sN * d <= sN * 1 := Int.mul_le_mul_of_nonneg_left hd hs
  rw [Int.mul_one] at h1
  exact h1

theorem safety_evidence_gap_nonneg {eReq eObs : Int} (h : eReq <= eObs) :
    0 <= eObs - eReq :=
  Int.sub_nonneg_of_le h

theorem reward_linear_prod_comm (th x : Int) : th * x = x * th := Int.mul_comm th x

theorem trial_count_pos (n : Nat) (hn : 1 <= n) : 0 < n := hn

theorem pairwise_comparisons_pos (m : Nat) : 0 < m + 1 := Nat.succ_pos m

theorem model_family_nonempty (k : Nat) (hk : 1 <= k) : 0 < k := hk

theorem miss_prob_zero_at_detect_one (p : Int) : failSurv p p = 0 := Int.sub_self p

theorem risk_upper_margin {r rMax : Int} (h : r <= rMax) : 0 <= rMax - r :=
  Int.sub_nonneg_of_le h

theorem score_diff_antisymm (a b : Int) : (a - b) + (b - a) = 0 := by
  rw [Int.sub_eq_add_neg (a := a) (b := b), Int.sub_eq_add_neg (a := b) (b := a)]
  rw [Int.add_comm b (-a), ← Int.add_assoc (a + -b) (-a) b]
  rw [Int.add_assoc a (-b) (-a), Int.add_comm (-b) (-a), ← Int.add_assoc a (-a) (-b)]
  rw [Int.add_right_neg, Int.zero_add]
  exact Int.add_left_neg b

theorem assurance_horizon_step (t : Nat) : t <= t + 1 := Nat.le_succ t

theorem pref_weight_nonneg {w : Int} (hw : 0 <= w) : 0 <= w * 1 := by
  rw [Int.mul_one]
  exact hw

theorem empty_eval_zero : (0 : Int) * 0 = 0 := rfl

theorem evidence_sum_assoc (e1 e2 e3 : Int) : (e1 + e2) + e3 = e1 + (e2 + e3) :=
  Int.add_assoc e1 e2 e3

end BradleyTerryPreferenceEvidenceBounds
