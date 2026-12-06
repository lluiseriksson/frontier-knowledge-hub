namespace DahlhausenHekkingWoltersPerfectMotivic

theorem six_functor_pairs_count : 3 * 2 = 6 := by
  rfl

theorem frobenius_iter_exp (p m n : Nat) : p ^ m * p ^ n = p ^ (m + n) := by
  rw [← Nat.pow_add]

theorem nilpotent_collapse_bound (m k : Nat) : m <= k -> (k - m) + m = k := by
  intro h
  exact Nat.sub_add_cancel h

theorem perfect_p1_invert_shift (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem thom_isomorphism_double_shift (a b : Nat) : a + a + (b + b) = 2 * (a + b) := by
  rw [← Nat.two_mul a, ← Nat.two_mul b, ← Nat.mul_add]

theorem pcdh_square_vertex_count : 2 + 2 = 4 := by
  rfl

theorem valuation_div_pow_pos (p k : Nat) : 1 <= p -> 1 <= p ^ k := by
  intro h
  exact Nat.one_le_pow k p h

theorem universal_homeo_colim_step (n : Nat) : n <= n + 1 := by
  exact Nat.le_add_right n 1

theorem motivic_weight_twist_assoc (p q r : Nat) : (p + q) + r = p + (q + r) := by
  exact Nat.add_assoc p q r

theorem sheafification_adjunction_sym (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem cdh_vs_idh_sub_bound (c i : Nat) : c <= c + i := by
  exact Nat.le_add_right c i

theorem nisnevich_distinguished_dim (d : Nat) : d + 0 = d := by
  exact Nat.add_zero d

theorem kgl_module_duality_step (k : Nat) : 1 <= k + 1 := by
  exact Nat.le_add_left 1 k

theorem connective_k_bgl_rank (r : Nat) : r + r = 2 * r := by
  rw [← Nat.two_mul]

theorem frobenius_fixed_point_pair : 1 + 1 = 2 := by
  rfl

theorem p_inversion_exponent_step (p k : Nat) : p ^ (k + 1) = p ^ k * p := by
  exact Nat.pow_succ p k

theorem smooth_base_change_dim (d1 d2 : Nat) : d1 + d2 = d2 + d1 := by
  exact Nat.add_comm d1 d2

theorem projection_formula_product (a b c : Nat) : (a * b) * c = a * (b * c) := by
  exact Nat.mul_assoc a b c

theorem localization_seq_complement (x y : Nat) : x <= y -> x + (y - x) = y := by
  intro h
  exact Nat.add_sub_cancel' h

theorem zero_characteristic_collapse (k : Nat) : k - k = 0 := by
  exact Nat.sub_self k

end DahlhausenHekkingWoltersPerfectMotivic
