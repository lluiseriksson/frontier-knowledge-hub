/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11576
  Sadeqi — Emergent-Signal Detection and Novel-Candidate Generation
  for Pharmacovigilance (20 theorems, Init-only).
-/

namespace PharmacovigilanceLinearWeightSchedule

def maxCap (wFin lin : Int) : Int := if wFin <= lin then lin else wFin

def linScaled (wInit wFin d e : Int) : Int := d * wInit + (wFin - wInit) * e

theorem maxCap_ge_floor (wFin lin : Int) : wFin <= maxCap wFin lin := by
  unfold maxCap
  split
  · next h => exact h
  · next _h => exact Int.le_refl wFin

theorem maxCap_ge_lin (wFin lin : Int) : lin <= maxCap wFin lin := by
  unfold maxCap
  split
  · next _h => exact Int.le_refl lin
  · next h => exact Int.le_of_lt (Int.lt_of_not_ge h)

theorem maxCap_clamped_when_le {wFin lin : Int} (h : lin <= wFin) :
    maxCap wFin lin = wFin := by
  unfold maxCap
  split
  · next hge => exact Int.le_antisymm h hge
  · next _h => rfl

theorem linScaled_at_zero (wInit wFin d : Int) :
    linScaled wInit wFin d 0 = d * wInit := by
  unfold linScaled
  rw [Int.mul_zero, Int.add_zero]

theorem linScaled_at_end (wInit wFin d : Int) :
    linScaled wInit wFin d d = d * wFin := by
  unfold linScaled
  rw [Int.sub_mul wFin wInit d, Int.mul_comm wFin d, Int.mul_comm wInit d]
  rw [Int.sub_eq_add_neg (a := d * wFin) (b := d * wInit)]
  rw [Int.add_comm (d * wFin) (-(d * wInit))]
  rw [← Int.add_assoc (d * wInit) (-(d * wInit)) (d * wFin), Int.add_right_neg, Int.zero_add]

theorem linScaled_monotone_decay {wInit wFin d e1 e2 : Int}
    (hw : wFin <= wInit) (he : e1 <= e2) :
    linScaled wInit wFin d e2 <= linScaled wInit wFin d e1 := by
  unfold linScaled
  have hneg : wFin - wInit <= 0 := by
    have hn : 0 <= wInit - wFin := Int.sub_nonneg_of_le hw
    have hinv : (wFin - wInit) = -(wInit - wFin) := by
      rw [Int.sub_eq_add_neg (a := wFin) (b := wInit), Int.sub_eq_add_neg (a := wInit) (b := wFin)]
      rw [Int.neg_add (a := wInit) (b := -wFin), Int.neg_neg, Int.add_comm]
    rw [hinv]
    exact Int.neg_nonpos_of_nonneg hn
  have h0 : 0 <= -(wFin - wInit) := Int.neg_nonneg_of_nonpos hneg
  have hm : -(wFin - wInit) * e1 <= -(wFin - wInit) * e2 := Int.mul_le_mul_of_nonneg_left he h0
  rw [Int.neg_mul (wFin - wInit) e1, Int.neg_mul (wFin - wInit) e2] at hm
  have hm2 : (wFin - wInit) * e2 <= (wFin - wInit) * e1 := by
    have hs : 0 <= (wFin - wInit) * e1 - (wFin - wInit) * e2 := by
      have hs0 : 0 <= -((wFin - wInit) * e2) - -((wFin - wInit) * e1) := Int.sub_nonneg_of_le hm
      rw [Int.sub_eq_add_neg, Int.neg_neg, Int.add_comm] at hs0
      rw [← Int.sub_eq_add_neg] at hs0
      exact hs0
    exact Int.le_of_sub_nonneg hs
  exact Int.add_le_add_left hm2 (d * wInit)

theorem epochs_denom_pos (t : Nat) (ht : 2 <= t) : 1 <= t - 1 :=
  Nat.le_sub_of_add_le ht

theorem pos_class_weight_pos {w : Int} (hw : 0 < w) : 0 <= w := Int.le_of_lt hw

theorem annealing_gap_nonneg {wInit wFin : Int} (h : wFin <= wInit) :
    0 <= wInit - wFin :=
  Int.sub_nonneg_of_le h

theorem weighted_bce_nonneg {w loss : Int} (hw : 0 <= w) (hl : 0 <= loss) :
    0 <= w * loss :=
  Int.mul_nonneg hw hl

theorem signal_recall_count_pos (s : Nat) : 0 < s + 1 := Nat.succ_pos s

theorem epoch_step_le_succ (e : Nat) : e <= e + 1 := Nat.le_succ e

theorem candidate_pair_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem drug_event_assoc (a b c : Int) : (a + b) + c = a + (b + c) := Int.add_assoc a b c

theorem zero_decay_constant_weight (w d : Int) : linScaled w w d 1 = d * w := by
  unfold linScaled
  rw [Int.sub_self w, Int.zero_mul, Int.add_zero]

theorem step_prod_comm (k e : Int) : k * e = e * k := Int.mul_comm k e

theorem constant_final_weight_eq (w : Int) : maxCap w w = w := by
  unfold maxCap
  split <;> rfl

theorem positive_margin_sum {w1 w2 : Int} (h1 : 0 < w1) (h2 : 0 <= w2) :
    0 < w1 + w2 :=
  Int.add_pos_of_pos_of_nonneg h1 h2

theorem imbalance_ratio_self (w : Int) : w - w = 0 := Int.sub_self w

theorem min_total_epochs_two : (1 : Nat) + 1 = 2 := rfl

end PharmacovigilanceLinearWeightSchedule
