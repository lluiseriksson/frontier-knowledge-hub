namespace TwoColorPartitionsOddMin

def refinedShift (k a b c : Nat) : Nat :=
  1 + a + b + 2 * k * c + c * (c - 1)

def blueMinEven (t k : Nat) : Nat := (2 * t + 1) + 2 * k - 1

theorem blueMinEven_formula (t k : Nat) (hk : 1 ≤ k) :
    blueMinEven t k = 2 * (t + k) := by
  unfold blueMinEven
  have hk2 : 1 ≤ 2 * k := Nat.le_trans (by decide : 1 ≤ 2) (Nat.mul_le_mul_left 2 hk)
  rw [Nat.add_assoc (2 * t) 1 (2 * k), Nat.add_comm 1 (2 * k)]
  rw [← Nat.add_assoc (2 * t) (2 * k) 1, Nat.add_sub_cancel, ← Nat.mul_add 2 t k]

theorem greenMinEven_strict_gt_odd (t : Nat) :
    2 * t + 1 < 2 * t + 2 := Nat.succ_lt_succ (Nat.le_refl _)

theorem odd_smallest_part_positive (t : Nat) :
    1 ≤ 2 * t + 1 := Nat.succ_le_succ (Nat.zero_le _)

theorem refinedShift_positive (k a b c : Nat) :
    1 ≤ refinedShift k a b c := by
  unfold refinedShift
  rw [Nat.add_assoc 1 a b, Nat.add_assoc 1 (a + b) (2 * k * c), Nat.add_assoc 1 _ (c * (c - 1))]
  exact Nat.le_add_right 1 _

theorem refinedShift_even_gap_monotone (k1 k2 a b c : Nat) (h : k1 ≤ k2) :
    refinedShift k1 a b c ≤ refinedShift k2 a b c := by
  unfold refinedShift
  have hk : 2 * k1 * c ≤ 2 * k2 * c :=
    Nat.mul_le_mul_right c (Nat.mul_le_mul_left 2 h)
  exact Nat.add_le_add_right (Nat.add_le_add_left hk (1 + a + b)) (c * (c - 1))

theorem partition_distinct_blue_parity (c : Nat) :
    2 ∣ c * (c - 1) := by
  cases Nat.mod_two_eq_zero_or_one c with
  | inl he =>
    rcases Nat.dvd_of_mod_eq_zero he with ⟨m, rfl⟩
    exact ⟨m * (2 * m - 1), Nat.mul_assoc 2 m (2 * m - 1)⟩
  | inr ho =>
    cases c with
    | zero => contradiction
    | succ u =>
      have hu : u % 2 = 0 := by
        have hd := Nat.div_add_mod (u + 1) 2
        rw [ho] at hd
        have hu2 : u = 2 * ((u + 1) / 2) := Nat.succ.inj hd.symm
        rw [hu2, Nat.mul_mod_right]
      rcases Nat.dvd_of_mod_eq_zero hu with ⟨m, hm⟩
      have hs : u + 1 - 1 = 2 * m := by rw [Nat.add_sub_cancel]; exact hm
      rw [hs]
      exact ⟨(u + 1) * m, by
        rw [Nat.mul_comm (u + 1) (2 * m), Nat.mul_assoc 2 m (u + 1), Nat.mul_comm m (u + 1)]⟩

theorem c23_vanishing_n1_n2 (n : Nat) (h : n = 1 ∨ n = 2) :
    n < 3 := by
  cases h with
  | inl h1 => rw [h1]; decide
  | inr h2 => rw [h2]; decide

theorem c22_vanishing_n1 : 1 < 2 := by decide

theorem c23_min_blue_m3 : 3 * (2 * 0 + 1) = 3 := by decide

theorem c22_min_blue_m2 : 2 * (2 * 0 + 1) = 2 := by decide

theorem gf_q_power_add (m t a : Nat) :
    m * (2 * t + 1) + a = a + m * (2 * t + 1) := Nat.add_comm _ _

theorem sign_reversing_double_neg : (-1 : Int) * (-1) = 1 := by decide

theorem sign_flip_involution (e : Nat) :
    ((-1 : Int) ^ e) + ((-1 : Int) ^ (e + 1)) = 0 := by
  rw [Int.pow_succ (-1) e, Int.mul_neg, Int.mul_one, Int.add_right_neg]

theorem involution_cancels_pairs (k : Nat) :
    ((-1 : Int) ^ 0) + ((-1 : Int) ^ 1) + (k : Int) * 0 = 0 := by
  rw [Int.mul_zero, Int.add_zero]
  decide

theorem min_lower_bound_B_formula (n m : Nat) (_h : m ≤ n) :
    1 ≤ n - m + 1 := Nat.succ_le_succ (Nat.zero_le _)

theorem a_k_n_lower_pos (n : Nat) (hn : 1 ≤ n) :
    0 < n := hn

theorem refinedShift_k1_zero_even : refinedShift 1 0 0 0 = 1 := by decide

theorem refinedShift_k2_abc_111 : refinedShift 2 1 1 1 = 7 := by decide

theorem two_color_split_size_add (b g : Nat) :
    b + g = g + b := Nat.add_comm b g

theorem multiset_sum_q2_denom_pos (a b c : Nat) :
    0 < 1 + a + b + c := by
  rw [Nat.add_assoc 1 a b, Nat.add_assoc 1 (a + b) c, Nat.add_comm 1 (a + b + c)]
  exact Nat.succ_pos (a + b + c)

end TwoColorPartitionsOddMin
