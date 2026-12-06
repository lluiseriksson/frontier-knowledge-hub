namespace BraunlingRationalHaarDeterminant

theorem subgroup_index_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem lattice_exponent_add (a b : Nat) : 2 ^ (a + b) = 2 ^ a * 2 ^ b := by
  exact Nat.pow_add 2 a b

theorem lattice_index_le_join (a1 a2 b1 b2 : Nat) :
    a1 <= a2 -> b1 <= b2 -> a1 + b1 <= a2 + b2 := by
  intro ha hb
  exact Nat.add_le_add ha hb

theorem deligne_filtration_assoc (a b c : Nat) : (a * b) * c = a * (b * c) := by
  exact Nat.mul_assoc a b c

theorem rational_torsor_pos_pow (p k : Nat) : 1 <= p -> 1 <= p ^ k := by
  intro hp
  exact Nat.one_le_pow k p hp

theorem padic_valuation_scale_add (v a b : Nat) : v * (a + b) = v * a + v * b := by
  exact Nat.mul_add v a b

theorem compact_open_sub_cancel (m k : Nat) : m + k - k = m := by
  exact Nat.add_sub_cancel m k

theorem root_measure_unit_neutral (n : Nat) : n * 1 = n := by
  exact Nat.mul_one n

theorem zigzag_common_cap_bound (a b : Nat) : a <= a + b := by
  exact Nat.le_add_right a b

theorem structure_thm_real_rank_zero (g0 : Nat) : g0 + 0 = g0 := by
  exact Nat.add_zero g0

theorem signature_two_torsion_step (x y : Nat) : 2 * x + 2 * y = 2 * (x + y) := by
  rw [← Nat.mul_add]

theorem picard_unit_inv (k : Nat) : k * 1 + 0 = k := by
  rw [Nat.mul_one, Nat.add_zero]

theorem adeles_real_rank_pos : 1 <= 1 + 0 := by
  exact Nat.le_refl 1

theorem haar_exact_seq_dim (g1 g2 : Nat) : g1 + g2 = g2 + g1 := by
  exact Nat.add_comm g1 g2

theorem finite_quotient_card_pos (c : Nat) : 1 <= c + 1 := by
  exact Nat.le_add_left 1 c

theorem valuation_exponent_step (k : Nat) : 5 ^ (k + 1) = 5 ^ k * 5 := by
  exact Nat.pow_succ 5 k

theorem rational_ratio_cancel (m n : Nat) : m <= n -> m + (n - m) = n := by
  intro h
  exact Nat.add_sub_cancel' h

theorem determinant_line_rank_double (n : Nat) : n + n = 2 * n := by
  rw [← Nat.two_mul]

theorem vector_free_real_summand_zero : 0 * 1 = 0 := by
  rfl

theorem subgroup_tower_sum_ge (a b : Nat) : b <= a + b := by
  exact Nat.le_add_left b a

end BraunlingRationalHaarDeterminant
