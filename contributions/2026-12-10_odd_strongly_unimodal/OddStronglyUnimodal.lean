namespace OddStronglyUnimodal

theorem mod_three_coprime_one (k : Nat) :
    (2 * (3 * k + 1) * (3 * k + 1) + 1) % 3 = 0 := by
  have h : 2 * (3 * k + 1) * (3 * k + 1) + 1 = 3 * (6 * k * k + 4 * k + 1) := by
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one]
    have c1 : 2 * (3 * k) * (3 * k) = 3 * (6 * k * k) := by ac_rfl
    have c2 : 2 * (3 * k) + 2 * (3 * k) = 3 * (4 * k) := by
      rw [show (2 : Nat) * (3 * k) = 6 * k by ac_rfl, show 6 * k + 6 * k = 12 * k by rw [← Nat.add_mul]]
      rw [show 12 * k = (3 * 4) * k by rfl, Nat.mul_assoc]
    have c3 : 3 * (6 * k * k) + 3 * (4 * k) + 3 = 3 * (6 * k * k + 4 * k + 1) := by
      simp only [Nat.mul_add, Nat.mul_one]
    have e1 : 2 * (3 * k) * (3 * k) + 2 * (3 * k) + (2 * (3 * k) + 2) + 1 =
        (2 * (3 * k) * (3 * k) + (2 * (3 * k) + 2 * (3 * k))) + (2 + 1) := by ac_rfl
    rw [e1, show (2 : Nat) + 1 = 3 by rfl, c1, c2, c3]
  rw [h]
  exact Nat.mul_mod_right 3 (6 * k * k + 4 * k + 1)

theorem mod_three_coprime_two (k : Nat) :
    (2 * (3 * k + 2) * (3 * k + 2) + 1) % 3 = 0 := by
  have h : 2 * (3 * k + 2) * (3 * k + 2) + 1 = 3 * (6 * k * k + 8 * k + 3) := by
    simp only [Nat.mul_add, Nat.add_mul]
    have c1 : 2 * (3 * k) * (3 * k) = 3 * (6 * k * k) := by ac_rfl
    have c2 : 2 * (3 * k) * 2 + 4 * (3 * k) = 3 * (8 * k) := by
      have t1 : 2 * (3 * k) * 2 = 12 * k := by ac_rfl
      have t2 : 4 * (3 * k) = 12 * k := by ac_rfl
      rw [t1, t2, show 12 * k + 12 * k = 24 * k by rw [← Nat.add_mul]]
      rw [show 24 * k = (3 * 8) * k by rfl, Nat.mul_assoc]
    have c3 : 3 * (6 * k * k) + 3 * (8 * k) + 9 = 3 * (6 * k * k + 8 * k + 3) := by
      simp only [Nat.mul_add]
    have e1 : 2 * (3 * k) * (3 * k) + 2 * 2 * (3 * k) + (2 * (3 * k) * 2 + 2 * 2 * 2) + 1 =
        (2 * (3 * k) * (3 * k) + (2 * (3 * k) * 2 + 4 * (3 * k))) + (2 * 2 * 2 + 1) := by
      rw [show 2 * 2 * (3 * k) = 4 * (3 * k) by ac_rfl]
      ac_rfl
    rw [e1, show (2 : Nat) * 2 * 2 + 1 = 9 by rfl, c1, c2, c3]
  rw [h]
  exact Nat.mul_mod_right 3 (6 * k * k + 8 * k + 3)

theorem odd_rank_parity_even_plus_one (k : Nat) :
    (2 * k + 0 + 1) % 2 = 1 := by
  rw [Nat.add_zero, Nat.mul_comm, Nat.add_comm]
  exact Nat.add_mul_mod_self_right 1 k 2

theorem odd_rank_opposite_parity_sum (a b : Nat) :
    ((2 * a + 1) + (2 * b) + 1) % 2 = 0 := by
  have e : (2 * a + 1) + 2 * b + 1 = 2 * a + 2 * b + (1 + 1) := by ac_rfl
  rw [e, show (1 : Nat) + 1 = 2 by rfl]
  have e2 : 2 * a + 2 * b + 2 = 2 * (a + b + 1) := by
    simp only [Nat.mul_add, Nat.mul_one]
  rw [e2]
  exact Nat.mul_mod_right 2 (a + b + 1)

theorem zhou_rank2_gap_pos (u1 u2 : Int) (h : u2 < u1) :
    0 < u1 - u2 :=
  Int.sub_pos_of_lt h

theorem main_rank_diag_ineq (uNext uCur : Int) (h : uNext <= uCur) :
    0 <= uCur - uNext :=
  Int.sub_nonneg_of_le h

theorem two_step_diagonal_trans (u0 u1 u2 : Int)
    (h1 : u1 <= u0) (h2 : u2 <= u1) :
    u2 <= u0 :=
  Int.le_trans h2 h1

theorem unimodal_symmetry_rank (uPos uNeg : Int) (h : uPos = uNeg) :
    uPos - uNeg = 0 := by
  rw [h, Int.sub_self]

theorem peak_sum_lower_bound (peak rest : Int)
    (hp : 1 <= peak) (hr : 0 <= rest) :
    1 <= peak + rest := by
  have ht := Int.add_le_add hp hr
  rw [Int.add_zero] at ht
  exact ht

theorem left_right_arm_count_rank (r l m : Int) (h : r - l = m) :
    l + m = r := by
  rw [← h, Int.add_comm l (r - l), Int.sub_add_cancel]

theorem odd_part_double_minus_one (j : Nat) (hj : 1 <= j) :
    1 <= 2 * j - 1 := by
  have h2 : 2 <= 2 * j := by
    calc
      2 = 2 * 1 := (Nat.mul_one 2).symm
      _ <= 2 * j := Nat.mul_le_mul_left 2 hj
  exact Nat.le_sub_of_add_le h2

theorem congruences_mod_four_step (k : Nat) :
    (4 * k) % 4 = 0 :=
  Nat.mul_mod_right 4 k

theorem rank_shift_strict_chain (u0 u2 u4 : Int)
    (h1 : u2 < u0) (h2 : u4 < u2) :
    u4 < u0 :=
  Int.lt_trans h2 h1

theorem weight_sum_additivity (w1 w2 n : Int) (h : w1 + w2 = n) :
    n - w1 = w2 := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem zero_ou_star_equal_parity (c : Int) (h : c = 0) :
    c + 0 = 0 := by
  rw [h]
  rfl

theorem legendre_symbol_sq_one : (-1 : Int) * (-1) = 1 := rfl

theorem rank_index_nonneg_abs (m : Int) :
    0 <= m * m := by
  match Int.le_total 0 m with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -m := by
      have ht := Int.add_le_add_right h (-m)
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-m) * (-m) = m * m := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem half_partition_floor_bound (p halfN : Int) (h : 0 <= p) (hh : 0 <= halfN) :
    0 <= p + halfN :=
  Int.add_nonneg h hh

theorem peak_one_singleton_n1 : (2 : Nat) * 1 - 1 = 1 := rfl

theorem zero_rank_zero_n_empty : (0 : Nat) + 0 = 0 := rfl

end OddStronglyUnimodal
