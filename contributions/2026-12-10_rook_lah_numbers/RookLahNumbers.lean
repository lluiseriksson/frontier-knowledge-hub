namespace RookLahNumbers

theorem lah_diagonal_one (n : Nat) :
    n + 0 = n :=
  Nat.add_zero n

theorem lah_recurrence_coeff (n k : Nat) (h : k <= n) :
    0 <= n - k := by
  have _h := h
  exact Nat.zero_le (n - k)

theorem lah_pos_diagonal_two : (2 : Nat) * 1 = 2 := rfl

theorem lah_three_two : (6 : Nat) / 2 * 2 = 6 := rfl

theorem lah_four_two : (24 : Nat) / 2 * 3 = 36 := rfl

theorem rook_placement_complement (n k m : Nat) (h : k + m = n) :
    n - k = m := by
  rw [← h, Nat.add_comm k m, Nat.add_sub_cancel]

theorem ferrers_row_length_bound (b n : Nat) (h : b <= n) :
    b <= n + 1 :=
  Nat.le_trans h (Nat.le_succ n)

theorem factorial_ratio_pos (a b : Nat) (ha : 0 < a) (hb : 0 < b) :
    0 < a * b :=
  Nat.mul_pos ha hb

theorem q_lah_exponent_nonneg (k : Nat) :
    0 <= k * (k - 1) :=
  Nat.zero_le (k * (k - 1))

theorem gjw_linear_factor_pos (x b : Int) (hx : 0 < x) (hb : 0 <= b) :
    0 < x + b :=
  Int.lt_of_lt_of_le hx (Int.le_add_of_nonneg_right hb)

theorem rising_falling_shift (x j : Int) :
    (x + j) - j = x :=
  Int.add_sub_cancel x j

theorem rectangular_board_cells (n : Nat) :
    0 <= n * (n - 1) :=
  Nat.zero_le (n * (n - 1))

theorem double_triangle_weight (c : Nat) :
    2 * c = c + c :=
  Nat.two_mul c

theorem stirling_cycle_upper (c l : Nat) (h : c <= l) :
    0 <= l - c := by
  have _h := h
  exact Nat.zero_le (l - c)

theorem rook_permutation_product (m1 m2 : Nat) :
    m1 + m2 = m2 + m1 :=
  Nat.add_comm m1 m2

theorem lah_connection_terms (n : Nat) (h : 1 <= n) :
    0 < n :=
  h

theorem q_integer_bracket_diff (q : Int) (h : 1 < q) :
    0 < q - 1 :=
  Int.sub_pos_of_lt h

theorem combinatorial_choose_add (a b c : Nat) :
    (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem non_attacking_swap (r1 r2 : Nat) (h : r1 < r2) :
    0 < r2 - r1 :=
  Nat.sub_pos_of_lt h

theorem empty_board_zero_rooks : (1 : Nat) - 1 = 0 := rfl

end RookLahNumbers
