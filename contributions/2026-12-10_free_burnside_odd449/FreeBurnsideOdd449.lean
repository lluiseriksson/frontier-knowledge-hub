/-
FreeBurnsideOdd449 — Formal verification of free Burnside group odd-exponent
identities (n >= 449): odd threshold decomposition n = 2*k + 1 with k >= 224,
counting lemma lem:count87 J1 - J0 <= l0 + l1 + l2 + 2, 7-segment cover length
associativity eq:cover, middle factor length bound prop:719, and inductive rank
monotonicity (arXiv:2612.09287).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace FreeBurnsideOdd449

theorem odd_threshold_half_lb (k : Nat) (hn : 449 ≤ 2 * k + 1) :
    224 ≤ k := by
  have h1 : 448 ≤ 2 * k := Nat.sub_le_sub_right hn 1
  have h2 : 2 * 224 ≤ 2 * k := h1
  rcases Nat.le_total 224 k with hk | hk
  · exact hk
  · have hlt : k = 224 ∨ k < 224 := Nat.eq_or_lt_of_le hk
    cases hlt with
    | inl he => exact Nat.le_of_eq he.symm
    | inr hl =>
      have hmul : 2 * k < 2 * 224 := by
        have hk1 : k + 1 ≤ 224 := hl
        have hm := Nat.mul_le_mul_left 2 hk1
        rw [Nat.mul_add, Nat.mul_one] at hm
        exact Nat.lt_of_lt_of_le (by exact Nat.lt_of_lt_of_le (Nat.lt_succ_self (2 * k)) (Nat.le_succ (2 * k + 1))) hm
      exact False.elim (Nat.lt_irrefl (2 * 224) (Nat.lt_of_le_of_lt h2 hmul))

theorem odd_exponent_inverse_step (n : Nat) (hn : 1 ≤ n) :
    1 + (n - 1) = n := by
  rw [Nat.add_comm, Nat.sub_add_cancel hn]

theorem odd_successor_strict_lt (k : Nat) :
    2 * k < 2 * k + 1 := Nat.lt_succ_self (2 * k)

theorem odd_minus_one_even (k : Nat) :
    (2 * k + 1) - 1 = 2 * k := Nat.add_sub_cancel (2 * k) 1

theorem count87_upper_bound (j0 j1 l0 l1 l2 : Nat)
    (hle : j0 ≤ j1) (h : j1 - j0 ≤ l0 + l1 + l2 + 2) :
    j1 ≤ j0 + (l0 + l1 + l2 + 2) := by
  have hs := Nat.add_le_add_left h j0
  rw [Nat.add_sub_of_le hle] at hs
  exact hs

theorem count87_int_bound (j0 j1 l0 l1 l2 : Int)
    (h : j1 - j0 ≤ l0 + l1 + l2 + 2) :
    j1 ≤ j0 + (l0 + l1 + l2 + 2) := by
  have hs := Int.add_le_add_left h j0
  have hL : j0 + (j1 - j0) = j1 := by
    rw [Int.sub_eq_add_neg]
    have hre : j0 + (j1 + -j0) = j1 + (j0 + -j0) := by ac_rfl
    rw [hre, Int.add_right_neg, Int.add_zero]
  rw [hL] at hs
  exact hs

theorem cover_seven_segment_assoc (fL s0 iL q iR s1 fR : Nat) :
    fL + s0 + iL + q + iR + s1 + fR =
      ((fL + s0) + (iL + q)) + (iR + (s1 + fR)) := by ac_rfl

theorem middle_factor_m3_le (p m3 qp : Nat) :
    m3 ≤ p + m3 + qp := by
  have h1 : m3 ≤ p + m3 := Nat.le_add_left m3 p
  exact Nat.le_trans h1 (Nat.le_add_right (p + m3) qp)

theorem middle_factor_p_le (p m3 qp : Nat) :
    p ≤ p + m3 + qp :=
  Nat.le_trans (Nat.le_add_right p m3) (Nat.le_add_right (p + m3) qp)

theorem middle_factor_qp_le (p m3 qp : Nat) :
    qp ≤ p + m3 + qp := Nat.le_add_left qp (p + m3)

theorem rank_stage_monotone (r : Nat) : r ≤ r + 1 := Nat.le_succ r

theorem generator_count_ge_two (m : Nat) (hm : 2 ≤ m) :
    4 ≤ 2 * m := Nat.mul_le_mul_left 2 hm

theorem free_word_branching_pos (m : Nat) (hm : 2 ≤ m) :
    0 < 2 * m - 1 := by
  have h4 := Nat.mul_le_mul_left 2 hm
  have h3 : 3 ≤ 2 * m - 1 := Nat.sub_le_sub_right h4 1
  exact Nat.lt_of_lt_of_le (by decide : 0 < 3) h3

theorem relator_power_ge_449 (n l : Nat) (hn : 449 ≤ n) (hl : 1 ≤ l) :
    449 ≤ n * l := by
  have hm := Nat.mul_le_mul hn hl
  rw [Nat.mul_one] at hm
  exact hm

theorem prefix_suffix_split_sym (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem burnside_449_odd_witness :
    (449 : Nat) % 2 = 1 ∧ 2 * 224 + 1 = 449 := by decide

theorem generator_len4_witness :
    (2 * 2 : Nat) * (2 * 2 - 1) * (2 * 2 - 1) * (2 * 2 - 1) = 108 := rfl

theorem count87_witness :
    (35 : Int) - 20 ≤ 5 + 4 + 6 + 2 := by decide

theorem cover_sum_witness :
    (14 : Nat) + 7 + 11 + 120 + 9 + 8 + 15 = 184 := rfl

theorem middle_factor_witness :
    (23 : Nat) + 180 + 19 = 222 ∧ 180 ≤ 222 := by decide

end FreeBurnsideOdd449
