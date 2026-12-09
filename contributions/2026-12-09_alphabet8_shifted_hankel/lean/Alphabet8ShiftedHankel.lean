-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace Alphabet8ShiftedHankel

def shallitVal (c0 c1 : Int) : Int := 441 + 7 * c0 + 3 * c1

theorem alphabet_upper_bound (c0 c1 : Int) (h0 : c0 <= 1) (h1 : c1 <= 1) :
    shallitVal c0 c1 <= 451 := by
  unfold shallitVal
  have m0 : 7 * c0 <= 7 := by
    have h := Int.mul_le_mul_of_nonneg_left h0 (by decide : (0 : Int) <= 7)
    rw [Int.mul_one] at h
    exact h
  have m1 : 3 * c1 <= 3 := by
    have h := Int.mul_le_mul_of_nonneg_left h1 (by decide : (0 : Int) <= 3)
    rw [Int.mul_one] at h
    exact h
  have hs := Int.add_le_add (Int.add_le_add_left m0 441) m1
  exact Int.le_trans hs (by decide : (441 : Int) + 7 + 3 <= 451)

theorem alphabet_lower_bound (c0 c1 : Int) (h0 : -1 <= c0) (h1 : -1 <= c1) :
    431 <= shallitVal c0 c1 := by
  unfold shallitVal
  have m0 : -7 <= 7 * c0 := by
    have h := Int.mul_le_mul_of_nonneg_left h0 (by decide : (0 : Int) <= 7)
    have hneg : (7 : Int) * (-1) = -7 := by decide
    rw [hneg] at h
    exact h
  have m1 : -3 <= 3 * c1 := by
    have h := Int.mul_le_mul_of_nonneg_left h1 (by decide : (0 : Int) <= 3)
    have hneg : (3 : Int) * (-1) = -3 := by decide
    rw [hneg] at h
    exact h
  have hs := Int.add_le_add (Int.add_le_add_left m0 441) m1
  exact Int.le_trans (by decide : (431 : Int) <= 441 + -7 + -3) hs

theorem alphabet_strictly_positive (c0 c1 : Int) (h0 : -1 <= c0) (h1 : -1 <= c1) :
    0 < shallitVal c0 c1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 431) (alphabet_lower_bound c0 c1 h0 h1)

theorem coding_linear_offset (c0 c1 : Int) :
    shallitVal c0 c1 - 441 = 7 * c0 + 3 * c1 := by
  unfold shallitVal
  rw [Int.add_assoc 441 (7 * c0) (3 * c1), Int.add_comm 441 (7 * c0 + 3 * c1), Int.add_sub_cancel]

theorem zero_avoiding_of_lower_bound (a : Int) (h : 431 <= a) :
    a ≠ 0 :=
  Int.ne_of_gt (Int.lt_of_lt_of_le (by decide : (0 : Int) < 431) h)

theorem coding_all_eight_letters :
    shallitVal (-1) (-1) = 431 ∧
    shallitVal (-1) 0 = 434 ∧
    shallitVal (-1) 1 = 437 ∧
    shallitVal 0 (-1) = 438 ∧
    shallitVal 0 1 = 444 ∧
    shallitVal 1 (-1) = 445 ∧
    shallitVal 1 0 = 448 ∧
    shallitVal 1 1 = 451 := by
  decide

theorem mod7_determines_c1 (c0 c1 : Int)
    (hc0 : c0 = -1 ∨ c0 = 0 ∨ c0 = 1)
    (hc1 : c1 = -1 ∨ c1 = 0 ∨ c1 = 1)
    (hm : (7 * c0 + 3 * c1) % 7 = 0) :
    c1 = 0 := by
  rcases hc0 with rfl | rfl | rfl <;> rcases hc1 with rfl | rfl | rfl <;>
    exact (by revert hm; decide)

def hankel2Det (a0 a1 a2 : Int) : Int := a0 * a2 - a1 * a1

theorem hankel2_shift_invariant_zero (c : Int) :
    hankel2Det c c c = 0 := by
  unfold hankel2Det
  exact Int.sub_self (c * c)

theorem hankel2_neg_det_from_strict_peak (a0 a1 a2 : Int)
    (h0 : 0 <= a0) (h1 : a0 < a1) (h2 : a2 < a1) (ha2 : 0 <= a2) :
    hankel2Det a0 a1 a2 < 0 := by
  unfold hankel2Det
  have ha1 : 0 < a1 := Int.lt_of_le_of_lt h0 h1
  have m1 : a0 * a2 <= a1 * a2 := Int.mul_le_mul_of_nonneg_right (Int.le_of_lt h1) ha2
  have m2 : a1 * a2 < a1 * a1 := Int.mul_lt_mul_of_pos_left h2 ha1
  have mlt : a0 * a2 < a1 * a1 := Int.lt_of_le_of_lt m1 m2
  have hp : 0 < a1 * a1 - a0 * a2 := Int.sub_pos.mpr mlt
  have hneg : 0 - (a0 * a2 - a1 * a1) = a1 * a1 - a0 * a2 := by
    rw [Int.zero_sub, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.sub_eq_add_neg, Int.add_comm]
  exact Int.sub_pos.mp (by rw [hneg]; exact hp)

theorem hankel2_pos_det_from_strict_valley (a0 a1 a2 : Int)
    (ha1 : 0 <= a1) (h0 : a1 < a0) (h2 : a1 < a2) :
    0 < hankel2Det a0 a1 a2 := by
  unfold hankel2Det
  have m1 : a1 * a1 <= a1 * a2 := Int.mul_le_mul_of_nonneg_left (Int.le_of_lt h2) ha1
  have m2 : a1 * a2 < a0 * a2 := Int.mul_lt_mul_of_pos_right h0 (Int.lt_of_le_of_lt ha1 h2)
  exact Int.sub_pos.mpr (Int.lt_of_le_of_lt m1 m2)

def lambdaB (l1 l2 : Int) : Int := l1 + l2

theorem b_parity_from_signs (l1 l2 : Int)
    (h1 : l1 = 1 ∨ l1 = -1) (h2 : l2 = 1 ∨ l2 = -1) :
    lambdaB l1 l2 % 2 = 0 := by
  unfold lambdaB
  rcases h1 with rfl | rfl <;> rcases h2 with rfl | rfl <;> decide

theorem b_bounded_above (l1 l2 : Int) (h1 : l1 <= 1) (h2 : l2 <= 1) :
    lambdaB l1 l2 <= 2 :=
  Int.add_le_add h1 h2

theorem b_bounded_below (l1 l2 : Int) (h1 : -1 <= l1) (h2 : -1 <= l2) :
    -2 <= lambdaB l1 l2 :=
  Int.add_le_add h1 h2

theorem b_three_values (l1 l2 : Int)
    (h1 : l1 = 1 ∨ l1 = -1) (h2 : l2 = 1 ∨ l2 = -1) :
    lambdaB l1 l2 = -2 ∨ lambdaB l1 l2 = 0 ∨ lambdaB l1 l2 = 2 := by
  unfold lambdaB
  rcases h1 with rfl | rfl <;> rcases h2 with rfl | rfl <;> decide

theorem shallit_mod_9_distinct_from_0 (x : Int) (h : x % 9 ≠ 0) :
    x ≠ 0 := by
  intro hz
  rw [hz] at h
  exact h (by decide)

theorem c_even_odd_parity_check (s b : Int) (hs : s = 1 ∨ s = -1) (hb : b = -1 ∨ b = 0 ∨ b = 1) :
    s * b = -1 ∨ s * b = 0 ∨ s * b = 1 := by
  rcases hs with rfl | rfl <;> rcases hb with rfl | rfl | rfl <;> decide

theorem hankel1_nonzero_in_alphabet (c0 c1 : Int) (h0 : -1 <= c0) (h1 : -1 <= c1) :
    shallitVal c0 c1 ≠ 0 :=
  zero_avoiding_of_lower_bound (shallitVal c0 c1) (alphabet_lower_bound c0 c1 h0 h1)

theorem alphabet_width_is_20 :
    shallitVal 1 1 - shallitVal (-1) (-1) = 20 := by
  decide

theorem shift_reindexes_hankel (i r s : Int) :
    i + (r + s) = (i + r) + s := (Int.add_assoc i r s).symm

theorem concrete_prefix_hankel_check :
    hankel2Det 448 438 434 = 2588 ∧ hankel2Det 438 434 444 = 6116 := by
  decide

end Alphabet8ShiftedHankel
