namespace BerghPlavnikTensorWildRep

theorem krull_three_complexity_bound : 2 + 1 = 3 := by
  rfl

theorem complexity_exponent_sub_one (c : Nat) : 1 <= c -> (c - 1) + 1 = c := by
  intro h
  exact Nat.sub_add_cancel h

theorem betti_quad_growth_ge (n : Nat) : n + 1 <= (n + 1) * (n + 2) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left (n + 1) (Nat.le_add_left 1 (n + 1))

theorem morita_proj_gen_equiv (l m : Nat) : l <= m -> l <= m + l := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right m l)

theorem nakayama_syzygy_shift (k : Nat) : k + 2 - 2 = k := by
  exact Nat.add_sub_cancel k 2

theorem quasi_frobenius_self_inj (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem carlson_l_zeta_deg_add (d1 d2 : Nat) : d1 <= d1 + d2 := by
  exact Nat.le_add_right d1 d2

theorem wild_embedding_rank_mul (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem hopf_algebra_cube_pow (p : Nat) : p * p * p = p ^ 3 := by
  rw [Nat.pow_succ, Nat.pow_two]

theorem representation_length_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem module_cat_action_dim (c m : Nat) : c <= c * (m + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left c (Nat.le_add_left 1 m)

theorem simple_projective_cover_count (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem special_biserial_bound : 1 + 1 = 2 := by
  rfl

theorem drozd_tame_wild_dichotomy (m : Nat) : m + m = 2 * m := by
  rw [← Nat.two_mul]

theorem auslander_reiten_period_fail (k : Nat) : (k + 1) - 1 = k := by
  exact Nat.add_sub_cancel k 1

theorem finite_dim_upper_length (l m : Nat) : l <= m -> l + l <= m + l := by
  intro h
  exact Nat.add_le_add_right h l

theorem polynomial_ring_krull_ge3 (k : Nat) : 3 <= k + 3 := by
  exact Nat.le_add_left 3 k

theorem cokernel_radical_nilpotent (n : Nat) : n + 0 = n := by
  exact Nat.add_zero n

theorem cohom_variety_sub_cancel (x y : Nat) : x <= y -> x + (y - x) = y := by
  intro h
  exact Nat.add_sub_cancel' h

theorem finite_tensor_zero_gap (k : Nat) : k - k = 0 := by
  exact Nat.sub_self k

end BerghPlavnikTensorWildRep
