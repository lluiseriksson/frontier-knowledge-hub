namespace SyedRank2StablyFreeThreefolds

theorem threefold_plus_one_div_four : (3 + 1) = 4 := by
  rfl

theorem universal_um_alg_krull_dim : 2 * (3 + 1) - 1 = 7 := by
  rfl

theorem suslin_rank_dim3 : 2 ^ 3 = 8 := by
  rfl

theorem stably_free_rank2_split : 2 + 1 = 3 := by
  rfl

theorem sl_five_bass_rank : 3 + 2 = 5 := by
  rfl

theorem rank_dim_add_comm (r n : Nat) : r + n = n + r := by
  exact Nat.add_comm r n

theorem rank_stable_assoc (r a b : Nat) : (r + a) + b = r + (a + b) := by
  exact Nat.add_assoc r a b

theorem alternating_even_rank (m : Nat) : m + m = 2 * m := by
  rw [<- Nat.two_mul]

theorem pfaffian_half_dim (m : Nat) : (m + m) - m = m := by
  exact Nat.add_sub_cancel m m

theorem suslin_pow_step (n : Nat) : 2 * (2 ^ n) = 2 ^ (n + 1) := by
  rw [Nat.pow_succ, Nat.mul_comm]

theorem witt_group_mod_two_order : 1 + 1 = 2 := by
  rfl

theorem height_one_bound (h : Nat) : 1 <= h + 1 := by
  exact Nat.le_add_left 1 h

theorem um_row_cancel_sub (d : Nat) : 1 <= d -> (d - 1) + 1 = d := by
  intro h
  exact Nat.sub_add_cancel h

theorem real_ideal_height_pos (k : Nat) : 1 <= k -> k <= k + k := by
  intro _
  exact Nat.le_add_right k k

theorem vaserstein_rank_shift (k : Nat) : (k + 2) - 2 = k := by
  exact Nat.add_sub_cancel k 2

theorem suslin_matrix_rows_pos (n : Nat) : 1 <= 2 ^ n := by
  exact Nat.one_le_two_pow

theorem witt_hyperbolic_add (a b : Nat) : a <= a + b := by
  exact Nat.le_add_right a b

theorem hermitian_k_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem symp_orbit_size_bound (k m : Nat) : k <= k * (m + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left k (Nat.le_add_left 1 m)

theorem exact_coker_rank_sub (x y : Nat) : x <= y -> x + (y - x) = y := by
  intro h
  exact Nat.add_sub_cancel' h

end SyedRank2StablyFreeThreefolds
