namespace RomanSongTangHigherOrbitalIntegrals

theorem cyclic_deg_step (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem hochschild_term_shift (n : Nat) : (n + 2) - 2 = n := by
  exact Nat.add_sub_cancel n 2

theorem mackey_sum_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem semidirect_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem cartan_double_dim (d : Nat) : d + d = 2 * d := by
  rw [<- Nat.two_mul]

theorem jacobian_sub_cancel (a b : Nat) : a <= b -> a + (b - a) = b := by
  intro h
  exact Nat.add_sub_cancel' h

theorem rank_pos (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem root_dim_le (m n : Nat) : m <= m + n := by
  exact Nat.le_add_right m n

theorem nilpotent_codim_sub (g k : Nat) : g - k <= g := by
  exact Nat.sub_le g k

theorem orbital_weight_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem permutation_count_bound (s k : Nat) : s <= s * (k + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left s (Nat.le_add_left 1 k)

theorem cocycle_deg_monotone (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem deformation_trans (a b : Nat) : a <= b -> a <= b + a := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right b a)

theorem degree_zero_trace (k : Nat) : k + 0 = k := by
  exact Nat.add_zero k

theorem root_mult_nonneg (k : Nat) : 0 <= k := by
  exact Nat.zero_le k

theorem two_factor_pair : 1 + 1 = 2 := by
  rfl

theorem iwasawa_three_factors : 1 + 2 = 3 := by
  rfl

theorem sl3_cartan_three : 3 - 1 = 2 := by
  rfl

theorem rotation_block_four : 2 * 2 = 4 := by
  rfl

theorem zero_cocycle_base : (0 : Nat) + 0 = 0 := by
  rfl

end RomanSongTangHigherOrbitalIntegrals
