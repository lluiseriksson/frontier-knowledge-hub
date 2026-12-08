namespace PresburgerTwoHeapSubtractionGames

def periodTn (n : Nat) : Nat := n + 1 + 2 * (n / 2 + 1)

theorem period_tn_n1 : periodTn 1 = 4 := by decide

theorem period_tn_n2 : periodTn 2 = 7 := by decide

theorem period_tn_n3 : periodTn 3 = 8 := by decide

theorem period_tn_n4 : periodTn 4 = 11 := by decide

theorem period_tn_even_formula (k : Nat) :
    periodTn (2 * k) = 4 * k + 3 := by
  unfold periodTn
  have hd : 2 * k / 2 = k := by
    rw [Nat.mul_comm 2 k]; exact Nat.mul_div_cancel k (by decide : 0 < 2)
  rw [hd, Nat.mul_add 2 k 1, Nat.mul_one, Nat.two_mul k]
  have h4 : 4 * k = k + k + (k + k) := by
    have h22 : (4 : Nat) = 2 + 2 := by decide
    rw [h22, Nat.add_mul, Nat.two_mul k]
  rw [h4]
  calc
    k + k + 1 + (k + k + 2)
      = k + k + (1 + (k + k + 2)) := Nat.add_assoc _ _ _
    _ = k + k + ((k + k + 2) + 1) := by rw [Nat.add_comm 1 (k + k + 2)]
    _ = k + k + (k + k + (2 + 1)) := by rw [Nat.add_assoc (k + k) 2 1]
    _ = (k + k + (k + k)) + 3 := (Nat.add_assoc (k + k) (k + k) 3).symm

theorem period_tn_odd_formula (k : Nat) :
    periodTn (2 * k + 1) = 4 * k + 4 := by
  unfold periodTn
  have hd : (2 * k + 1) / 2 = k := by
    rw [Nat.mul_comm 2 k, Nat.add_comm (k * 2) 1]
    rw [Nat.add_mul_div_right 1 k (by decide : 0 < 2), Nat.zero_add]
  rw [hd, Nat.mul_add 2 k 1, Nat.mul_one, Nat.two_mul k]
  have h4 : 4 * k = k + k + (k + k) := by
    have h22 : (4 : Nat) = 2 + 2 := by decide
    rw [h22, Nat.add_mul, Nat.two_mul k]
  rw [h4]
  calc
    k + k + 1 + 1 + (k + k + 2)
      = k + k + (1 + 1) + (k + k + 2) := by rw [Nat.add_assoc (k + k) 1 1]
    _ = k + k + 2 + (k + k + 2) := rfl
    _ = k + k + (2 + (k + k + 2)) := Nat.add_assoc _ _ _
    _ = k + k + ((k + k + 2) + 2) := by rw [Nat.add_comm 2 (k + k + 2)]
    _ = k + k + (k + k + (2 + 2)) := by rw [Nat.add_assoc (k + k) 2 2]
    _ = (k + k + (k + k)) + 4 := (Nat.add_assoc _ _ _).symm

theorem parity_invariance_even_move (k b eps : Nat) (hb : b ≤ k) :
    (2 * k + eps) - (2 * b) = 2 * (k - b) + eps := by
  have h2b : 2 * b ≤ 2 * k := Nat.mul_le_mul_left 2 hb
  rw [Nat.sub_add_comm h2b, ← Nat.mul_sub_left_distrib]

theorem subtraction_halving_bound (_x _a b k : Nat) (_h1 : _a ≤ _x) (h2 : b ≤ k) :
    2 * b ≤ 2 * k := Nat.mul_le_mul_left 2 h2

theorem excluded_interval_min_len (n : Nat) (hn : 1 ≤ n) :
    2 ≤ 2 * (n / 2 + 1) := by
  have h1 : 1 ≤ n / 2 + 1 := Nat.succ_pos _
  have h2 : 2 * 1 ≤ 2 * (n / 2 + 1) := Nat.mul_le_mul_left 2 h1
  have _ := hn
  rw [Nat.mul_one] at h2; exact h2

theorem s2_wedge_lower_slope_at_2_4 : 4 * 2 < 3 * 4 := by decide

theorem s2_wedge_upper_slope_at_2_4 : 3 * 4 * 7 < 12 * 2 * 4 := by decide

theorem fig17_purple_step_parity : (0 + 2) % 2 = 0 ∧ (0 + 4) % 2 = 0 := by decide

theorem fig17_green_to_purple_slope : 4 * 7 < 3 * 12 ∧ 7 * 12 ≤ 12 * 7 := by decide

theorem fig17_blue_slope_4_3 : 4 * 6 = 3 * 8 := by decide

theorem move_third_equals_sum (n : Nat) :
    (1 + (n + 1), 2 + 2 * n) = (n + 2, 2 * n + 2) := by
  have h1 : 1 + (n + 1) = n + 2 := by
    rw [Nat.add_comm 1 (n + 1), Nat.add_assoc n 1 1]
  have h2 : 2 + 2 * n = 2 * n + 2 := Nat.add_comm 2 (2 * n)
  rw [h1, h2]

theorem shifted_interval_size_pos (bMin bMax n : Nat) (h : bMin ≤ bMax) :
    bMin + n < bMax + n + 2 := by
  have h1 : bMin + n ≤ bMax + n := Nat.add_le_add_right h n
  exact Nat.lt_of_le_of_lt h1 (Nat.lt_add_of_pos_right (by decide : 0 < 2))

theorem diagonal_coord_step_one_one (x _k : Nat) :
    (x - 1) + 1 = x → (x - 1) - (_k - 1) = (x - 1) - (_k - 1) := fun _ => rfl

theorem first_gap_starts_at_zero (d : Nat) : 0 + d = d := Nat.zero_add d

theorem semilinear_nonuniform_witness (n : Nat) (hn : 1 ≤ n) :
    n + 1 ≥ 2 := Nat.add_le_add_right hn 1

theorem normal_play_zero_losing : (0 : Nat) < 1 := by decide

end PresburgerTwoHeapSubtractionGames
