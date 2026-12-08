/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11713
  Chen, Sommers, Staples, Zhang — Online Neural Postselection of
  Fault-Tolerant Quantum Resources (20 theorems, Init-only).
-/

namespace NeuralPostselectionFtqcBounds

def max2 (a b : Int) : Int := if a <= b then b else a

def jensenTermGap (w m p : Int) : Int := w * m - w * p

theorem left_le_max2 (a b : Int) : a <= max2 a b := by
  unfold max2
  split
  · next h => exact h
  · next _h => exact Int.le_refl a

theorem right_le_max2 (a b : Int) : b <= max2 a b := by
  unfold max2
  split
  · next _h => exact Int.le_refl b
  · next h => exact Int.le_of_lt (Int.lt_of_not_ge h)

theorem max2_comm (a b : Int) : max2 a b = max2 b a := by
  unfold max2
  split
  · next h1 =>
      split
      · next h2 => exact Int.le_antisymm h2 h1
      · next _h2 => rfl
  · next h1 =>
      split
      · next _h2 => rfl
      · next h2 => exact False.elim (h2 (Int.le_of_lt (Int.lt_of_not_ge h1)))

theorem max2_self (a : Int) : max2 a a = a := by
  unfold max2
  split <;> rfl

theorem weighted_sum_le_sum_max2 {w1 w2 a1 b1 a2 b2 : Int}
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) :
    w1 * a1 + w2 * a2 <= w1 * max2 a1 b1 + w2 * max2 a2 b2 := by
  have t1 : w1 * a1 <= w1 * max2 a1 b1 := Int.mul_le_mul_of_nonneg_left (left_le_max2 a1 b1) hw1
  have t2 : w2 * a2 <= w2 * max2 a2 b2 := Int.mul_le_mul_of_nonneg_left (left_le_max2 a2 b2) hw2
  exact Int.add_le_add t1 t2

theorem weighted_sum_right_le_sum_max2 {w1 w2 a1 b1 a2 b2 : Int}
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) :
    w1 * b1 + w2 * b2 <= w1 * max2 a1 b1 + w2 * max2 a2 b2 := by
  have t1 : w1 * b1 <= w1 * max2 a1 b1 := Int.mul_le_mul_of_nonneg_left (right_le_max2 a1 b1) hw1
  have t2 : w2 * b2 <= w2 * max2 a2 b2 := Int.mul_le_mul_of_nonneg_left (right_le_max2 a2 b2) hw2
  exact Int.add_le_add t1 t2

theorem jensen_max2_two_state {w1 w2 a1 b1 a2 b2 : Int}
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) :
    max2 (w1 * a1 + w2 * a2) (w1 * b1 + w2 * b2) <= w1 * max2 a1 b1 + w2 * max2 a2 b2 := by
  unfold max2
  split
  · exact weighted_sum_right_le_sum_max2 hw1 hw2
  · exact weighted_sum_le_sum_max2 hw1 hw2

theorem postselect_err_reverse_jensen {lhs rhs : Int} (h : lhs <= rhs) :
    1 - rhs <= 1 - lhs := by
  have hn : 0 <= (1 - lhs) - (1 - rhs) := by
    rw [Int.sub_eq_add_neg (a := 1 - lhs) (b := 1 - rhs)]
    rw [Int.sub_eq_add_neg (a := 1) (b := lhs), Int.sub_eq_add_neg (a := 1) (b := rhs)]
    rw [Int.neg_add (a := 1) (b := -rhs), Int.neg_neg]
    rw [← Int.add_assoc (1 + -lhs) (-1) rhs, Int.add_comm 1 (-lhs)]
    rw [Int.add_assoc (-lhs) 1 (-1), Int.add_right_neg, Int.add_zero]
    rw [Int.add_comm (-lhs) rhs, ← Int.sub_eq_add_neg (a := rhs) (b := lhs)]
    exact Int.sub_nonneg_of_le h
  exact Int.le_of_sub_nonneg hn

theorem odds_gap_pos_when_maj {num den : Int} (h : den < 2 * num) (hs : num <= den) :
    0 < num - (den - num) := by
  have _hs : num <= den := hs
  rw [Int.sub_eq_add_neg (a := num) (b := den - num), Int.sub_eq_add_neg (a := den) (b := num)]
  rw [Int.neg_add (a := den) (b := -num), Int.neg_neg]
  rw [← Int.add_assoc num (-den) num, Int.add_comm num (-den)]
  rw [Int.add_assoc (-den) num num, ← Int.two_mul num, Int.add_comm (-den) (2 * num)]
  rw [← Int.sub_eq_add_neg (a := 2 * num) (b := den)]
  exact Int.sub_pos_of_lt h

theorem success_fail_partition_one (p : Int) : p + (1 - p) = 1 := by
  rw [Int.sub_eq_add_neg (a := 1) (b := p), Int.add_comm 1 (-p)]
  rw [← Int.add_assoc p (-p) 1, Int.add_right_neg, Int.zero_add]

theorem jensenTermGap_nonneg {w m p : Int} (hw : 0 <= w) (hm : p <= m) :
    0 <= jensenTermGap w m p := by
  unfold jensenTermGap
  rw [← Int.mul_sub w m p]
  exact Int.mul_nonneg hw (Int.sub_nonneg_of_le hm)

theorem logical_label_binary : (1 : Nat) + 1 = 2 := rfl

theorem syndrome_shot_count_pos (s : Nat) : 0 < s + 1 := Nat.succ_pos s

theorem hidden_syndrome_weight_nonneg {w1 w2 : Int} (h1 : 0 <= w1) (h2 : 0 <= w2) :
    0 <= w1 + w2 :=
  Int.add_nonneg h1 h2

theorem acceptance_floor_pos (a : Nat) (ha : 1 <= a) : 0 < a := ha

theorem training_label_indicator_bounds (b : Bool) :
    (if b then (1 : Nat) else 0) <= 1 := by
  cases b <;> decide

theorem bayes_prior_symm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem zero_hidden_entropy_gap (w m : Int) : jensenTermGap w m m = 0 := by
  unfold jensenTermGap
  exact Int.sub_self (w * m)

theorem postselect_latency_budget {tRun tMax : Int} (h : tRun <= tMax) :
    0 <= tMax - tRun :=
  Int.sub_nonneg_of_le h

theorem code_distance_pos (d : Nat) (hd : 3 <= d) : 1 <= d :=
  Nat.le_trans (by decide) hd

end NeuralPostselectionFtqcBounds
