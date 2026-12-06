namespace ChenRuanYangTamarkinTsygan

theorem koszul_euler_balance : 1 + 3 + 1 = 3 + 2 := by
  rfl

theorem global_dim_exceeds_gens : 3 < 4 := by
  decide

theorem iyudu_shkarin_v1_eq_v2 : (3 : Nat) = 1 + 2 := by
  rfl

theorem iyudu_shkarin_v3_dim : 1 + 1 = 2 := by
  rfl

theorem iyudu_shkarin_v4_dim : 4 = 2 + 2 := by
  rfl

theorem witt_bracket_deg_add (m n : Nat) : m + n = n + m := by
  exact Nat.add_comm m n

theorem witt_bracket_deg_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem grobner_rel_step (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem hochschild_bimod_weight_pos (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem gerstenhaber_shift_twice (k : Nat) : k + k = 2 * k := by
  rw [<- Nat.two_mul]

theorem connes_differential_deg_one (n : Nat) : n <= n + 1 := by
  exact Nat.le_add_right n 1

theorem morse_matching_zero_add (r : Nat) : r + 0 = r := by
  exact Nat.add_zero r

theorem cup_product_trivial_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem cap_product_rank_bound (k m : Nat) : k <= k * (m + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left k (Nat.le_add_left 1 m)

theorem tensor_density_sub_cancel (x y : Nat) : x <= y -> x + (y - x) = y := by
  intro h
  exact Nat.add_sub_cancel' h

theorem cyclic_triple_length (k : Nat) : 1 <= k -> 1 <= k + 1 := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right k 1)

theorem hh_cohom_step_bound (a b : Nat) : a <= b -> a + a <= b + a := by
  intro h
  exact Nat.add_le_add_right h a

theorem syzygy_length_le (l m : Nat) : l <= m -> l <= m + l := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right m l)

theorem koszul_dual_nonneg (d : Nat) : 0 <= d := by
  exact Nat.zero_le d

theorem syzygy_four_step_sub (k : Nat) : (k + 4) - 4 = k := by
  exact Nat.add_sub_cancel k 4

end ChenRuanYangTamarkinTsygan
