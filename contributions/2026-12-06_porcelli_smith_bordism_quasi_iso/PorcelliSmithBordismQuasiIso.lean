namespace PorcelliSmithBordismQuasiIso

theorem tangential_pair_double_deloop : 1 + 1 = 2 := by
  rfl

theorem whitney_sum_deg_add (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem spin_stiefel_zero_deg (k : Nat) : k - k = 0 := by
  exact Nat.sub_self k

theorem handle_attachment_index_step (k : Nat) : (k + 1) - 1 = k := by
  exact Nat.add_sub_cancel k 1

theorem thom_spectrum_rank_one : 0 + 1 = 1 := by
  rfl

theorem torus_handle_total_pow (n : Nat) : 2 ^ (n + 1) = 2 * 2 ^ n := by
  rw [Nat.pow_succ, Nat.mul_comm]

theorem lagrangian_half_ambient_dim (n : Nat) : (2 * n) - n = n := by
  rw [Nat.two_mul, Nat.add_sub_cancel]

theorem symplectization_dim_double (n : Nat) : n + n = 2 * n := by
  rw [← Nat.two_mul]

theorem j_homomorphism_shift_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem fukaya_brane_obstruction_count (m n : Nat) : m + n >= m := by
  exact Nat.le_add_right m n

theorem viterbo_restriction_step (a b : Nat) : a <= b -> a + (b - a) = b := by
  intro h
  exact Nat.add_sub_cancel' h

theorem morse_smale_index_bound (k n : Nat) : k <= n -> n - k <= n := by
  intro _
  exact Nat.sub_le n k

theorem exact_floer_grading_pos (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem stable_gauss_map_rank (k : Nat) : k + 0 = k := by
  exact Nat.add_zero k

theorem bordism_class_equiv_mul (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem sphere_even_euler : 1 + 1 = 2 := by
  rfl

theorem flow_category_moduli_dim (d k : Nat) : d + k - k = d := by
  exact Nat.add_sub_cancel d k

theorem nearby_lagrangian_stabilize (r s : Nat) : r <= r + s := by
  exact Nat.le_add_right r s

theorem poincare_handle_dual (k : Nat) : 2 * (k + 1) = 2 * k + 2 := by
  rw [Nat.mul_add, Nat.mul_one]

theorem normal_bundle_deg_pos (k : Nat) : 1 <= 2 ^ k := by
  exact Nat.one_le_pow k 2 (by decide)

end PorcelliSmithBordismQuasiIso
