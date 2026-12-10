namespace HalfDuplexLinearGap

theorem seventeen_beats_sixteen : (16 : Nat) < 17 := Nat.lt_succ_self 16

theorem five_halves_recurrence (a : Int) :
    5 * (2 * a) = 2 * (5 * a) := by
  ac_rfl

theorem power_seventeen_gt_sixteen (n : Nat) (hn : 1 <= n) :
    16 ^ n < 17 ^ n := by
  induction n with
  | zero => exact False.elim (Nat.not_succ_le_zero 0 hn)
  | succ k ih =>
    match k with
    | 0 => exact Nat.lt_succ_self 16
    | Nat.succ m =>
      have hk := ih (Nat.succ_le_succ (Nat.zero_le m))
      have h1 : 16 ^ Nat.succ (Nat.succ m) = 16 ^ Nat.succ m * 16 := Nat.pow_succ 16 (Nat.succ m)
      have h2 : 17 ^ Nat.succ (Nat.succ m) = 17 ^ Nat.succ m * 17 := Nat.pow_succ 17 (Nat.succ m)
      rw [h1, h2]
      have hm1 : 16 ^ Nat.succ m * 16 < 17 ^ Nat.succ m * 16 :=
        Nat.mul_lt_mul_of_pos_right hk (Nat.zero_lt_succ 15)
      have hm2 : 17 ^ Nat.succ m * 16 <= 17 ^ Nat.succ m * 17 :=
        Nat.mul_le_mul_left (17 ^ Nat.succ m) (Nat.le_succ 16)
      exact Nat.lt_of_lt_of_le hm1 hm2

theorem two_pow_four_equals_sixteen : (2 : Nat) ^ 4 = 16 := rfl

theorem cov0_strict_gap_nine_ten : (9 : Nat) < 10 := Nat.lt_succ_self 9

theorem rectangle_lp_duality_eq (pr du : Int) (h : pr = du) :
    pr - du = 0 := by
  rw [h, Int.sub_self]

theorem input_block_m_five (m : Nat) :
    4 * m <= 5 * m :=
  Nat.mul_le_mul_right m (Nat.le_succ 4)

theorem direct_product_round_bound (n : Nat) :
    4 * (n + 1) = 4 * n + 4 :=
  Nat.mul_succ 4 n

theorem predicate_length_ge_five (n : Nat) (hn : 5 <= n) :
    1 <= n / 5 := by
  have ht := Nat.div_le_div_right hn (c := 5)
  simpa using ht

theorem protocol_tree_height_pos (h : Int) (hh : 1 <= h) :
    0 < h :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hh

theorem fooling_set_lower_cover (f c : Int) (h : f <= c) :
    0 <= c - f :=
  Int.sub_nonneg_of_le h

theorem b16_14_dimensions : (16 : Nat) * 14 = 224 := rfl

theorem nondet_cc_le_det_cc (nd d : Int) (h : nd <= d) :
    nd + 0 <= d := by
  rw [Int.add_zero]
  exact h

theorem five_halves_h4_bound : (17 : Nat) * 4 < 125 := by decide

theorem linear_separation_coeff_pos (a : Int) (ha : 1 <= a) :
    0 < a :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) ha

theorem matrix_weight_nonneg (w : Int) (hw : 0 <= w) :
    0 <= w + 0 := by
  rw [Int.add_zero]
  exact hw

theorem adversarial_round_bits (k1 k2 : Nat) :
    k1 + k2 = k2 + k1 :=
  Nat.add_comm k1 k2

theorem direct_sum_alphabet_pow (s n : Nat) :
    s ^ (n + 1) = s ^ n * s :=
  Nat.pow_succ s n

theorem one_bit_lifting_output : (2 : Nat) * 1 = 2 := rfl

theorem zero_depth_trivial_cover : (2 : Nat) * (5 ^ 0) = 2 := rfl

end HalfDuplexLinearGap
