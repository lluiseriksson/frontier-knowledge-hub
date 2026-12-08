-- Formalization of modular zero-sum triple arithmetic from arXiv:2612.11127
-- "Zero-sum triples in {-m,...,m}\{-b,b}: the case 3|b" (Marcos Cerrato).
-- Constructive Init-only Lean 4.36.0 module (ALL_ZERO_BAD).

namespace ZerosumTriplesModular

def remainingCount (m : Nat) : Nat := 2 * m - 2

theorem remaining_count_m4 : remainingCount 4 = 6 := rfl

theorem remaining_count_m7 : remainingCount 7 = 12 := rfl

theorem remaining_count_m10 : remainingCount 10 = 18 := rfl

theorem triple_count_m10 : remainingCount 10 / 3 = 6 := rfl

theorem mod3_one_gives_triple_divisible (k : Nat) :
    remainingCount (3 * k + 1) = 3 * (2 * k) := by
  rw [remainingCount]
  rw [Nat.mul_add 2 (3 * k) 1, Nat.mul_one, Nat.add_sub_cancel]
  rw [← Nat.mul_assoc 2 3 k, Nat.mul_comm 2 3, Nat.mul_assoc 3 2 k]

theorem partition_triple_count (k : Nat) :
    remainingCount (3 * k + 1) / 3 = 2 * k := by
  rw [mod3_one_gives_triple_divisible, Nat.mul_comm 3 (2 * k)]
  exact Nat.mul_div_cancel (2 * k) (by decide)

theorem transfer_homogeneous_zero (x y z : Int) (h : x + y + z = 0) :
    (3 * x) + (3 * y) + (3 * z) = 0 := by
  rw [← Int.mul_add 3 x y, ← Int.mul_add 3 (x + y) z, h, Int.mul_zero]

theorem transfer_neg_zero (x y z : Int) (h : x + y + z = 0) :
    (-x) + (-y) + (-z) = 0 := by
  rw [← Int.neg_add (a := x) (b := y), ← Int.neg_add (a := x + y) (b := z), h]
  rfl

theorem transfer_shift_balance (x y z : Int) (h : x + y + z = 0) :
    (3 * x + 1) + (3 * y + 1) + (3 * z - 2) = 0 := by
  have hx : 3 * x + 1 + (3 * y + 1) = 3 * x + 3 * y + 2 := by
    rw [Int.add_assoc (3 * x) 1 (3 * y + 1), Int.add_comm 1 (3 * y + 1)]
    rw [Int.add_assoc (3 * y) 1 1, ← Int.add_assoc (3 * x) (3 * y) (1 + 1)]
    rfl
  rw [hx, Int.add_assoc (3 * x + 3 * y) 2 (3 * z - 2)]
  rw [Int.add_comm 2 (3 * z - 2), Int.sub_add_cancel]
  exact transfer_homogeneous_zero x y z h

theorem transfer_neg_shift_balance (x y z : Int) (h : x + y + z = 0) :
    (-3 * x - 1) + (-3 * y - 1) + (-3 * z + 2) = 0 := by
  have hn : (-x) + (-y) + (-z) = 0 := transfer_neg_zero x y z h
  have hd : (-(3 * x) - 1) + (-(3 * y) - 1) = (-(3 * x) + -(3 * y)) - 2 := by
    rw [Int.sub_eq_add_neg (a := -(3 * x)) (b := 1), Int.sub_eq_add_neg (a := -(3 * y)) (b := 1)]
    rw [Int.add_assoc (-(3 * x)) (-1) (-(3 * y) + -1)]
    rw [Int.add_comm (-1) (-(3 * y) + -1), Int.add_assoc (-(3 * y)) (-1) (-1)]
    rw [← Int.add_assoc (-(3 * x)) (-(3 * y)) (-1 + -1)]
    rfl
  have ha : -(3 * x) - 1 = -3 * x - 1 := by rw [← Int.neg_mul]
  have hb : -(3 * y) - 1 = -3 * y - 1 := by rw [← Int.neg_mul]
  have hc : -(3 * z) + 2 = -3 * z + 2 := by rw [← Int.neg_mul]
  rw [← ha, ← hb, ← hc, hd, Int.sub_eq_add_neg (a := -(3 * x) + -(3 * y)) (b := 2)]
  rw [Int.add_assoc (-(3 * x) + -(3 * y)) (-2) (-(3 * z) + 2)]
  rw [Int.add_comm (-2) (-(3 * z) + 2), Int.add_assoc (-(3 * z)) 2 (-2)]
  rw [Int.add_right_neg, Int.add_zero]
  rw [← Int.mul_neg 3 x, ← Int.mul_neg 3 y, ← Int.mul_neg 3 z]
  exact transfer_homogeneous_zero (-x) (-y) (-z) hn

theorem symmetric_pair_sum_zero (c : Int) : (-c) + 0 + c = 0 := by
  rw [Int.add_zero, Int.add_left_neg]

theorem explicit_4_2_triple_a : (-4 : Int) + 1 + 3 = 0 := rfl

theorem explicit_4_2_triple_b : (-3 : Int) + (-1) + 4 = 0 := rfl

theorem explicit_4_4_triple_a : (-3 : Int) + 1 + 2 = 0 := rfl

theorem explicit_4_4_triple_b : (-2 : Int) + (-1) + 3 = 0 := rfl

theorem symmetric_bounds_sum_zero (m : Int) (hm : 0 ≤ m) :
    0 ≤ m + m := Int.add_nonneg hm hm

theorem excluded_triple_size : (3 : Nat) = 1 + 1 + 1 := rfl

theorem runs_cover_card_match (t : Nat) : 3 * t = t + t + t := by
  have h3 : (3 : Nat) = 1 + 1 + 1 := rfl
  rw [h3, Nat.add_mul, Nat.add_mul, Nat.one_mul]

theorem b_multiple_three_pos (q : Nat) (hq : 1 ≤ q) : 3 ≤ 3 * q := by
  exact Nat.mul_le_mul_left 3 hq

theorem exception_m4_count : remainingCount 4 / 3 = 2 := rfl

end ZerosumTriplesModular
