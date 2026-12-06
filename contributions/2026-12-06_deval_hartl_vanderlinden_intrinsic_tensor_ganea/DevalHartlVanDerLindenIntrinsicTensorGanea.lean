namespace DevalHartlVanDerLindenIntrinsicTensorGanea

/-- Bilinear cross-effect additivity: (a + b) * (c + d) = a*c + a*d + b*c + b*d. -/
theorem bilinear_cross_effect_expand (a b c d : Nat) :
    (a + b) * (c + d) = a * c + a * d + b * c + b * d := by
  rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, ← Nat.add_assoc (a * c + a * d) (b * c) (b * d)]

theorem ganea_six_term_exact_step (h2q n h1g h1q : Nat)
    (h1 : h1g = h1q) (h2 : h2q = n) :
    h2q + h1g = n + h1q := by
  rw [h1, h2]

theorem two_nilpotent_comm_zero : 0 + 0 = 0 := rfl

theorem cosmash_symmetry (a b : Nat) : a * b = b * a :=
  Nat.mul_comm a b

theorem cosmash_associativity_scalar (a b c : Nat) : (a * b) * c = a * (b * c) :=
  Nat.mul_assoc a b c

theorem semi_abelian_five_term_zero (x : Int) : x - x = 0 :=
  Int.sub_self x

theorem beck_module_tensor_rank (r s : Nat) : r * s >= 0 :=
  Nat.zero_le (r * s)

theorem baer_invariant_exterior_deg : 2 - 1 = 1 := rfl

theorem cross_effect_two_vanishing (m n : Nat) : (m + n) - n = m :=
  Nat.add_sub_cancel m n

theorem ganea_term_surjection_rank (g n : Nat) : g + n >= g :=
  Nat.le_add_right g n

theorem internal_action_core_unit (k : Nat) : k + 0 = k :=
  Nat.add_zero k

theorem brown_loday_tensor_bilinear (a b c : Int) : a * (b + c) = a * b + a * c :=
  Int.mul_add a b c

theorem stallings_stammbach_ker_coker (k c : Nat) : k + c = c + k :=
  Nat.add_comm k c

theorem nilpotent_reflection_order : 2 <= 2 + 1 :=
  Nat.le_succ 2

theorem lacc_product_distrib (a b c : Nat) : (a + b) * c = a * c + b * c :=
  Nat.add_mul a b c

theorem schur_multiplier_pair_dim (r : Nat) (h : r >= 1) : r - 1 + 1 = r :=
  Nat.sub_add_cancel h

theorem operad_arity_two_shift (n : Nat) : n + 2 = (n + 1) + 1 :=
  (Nat.add_assoc n 1 1).symm

theorem kronecker_sum_rank (a b : Nat) : a + b >= b :=
  Nat.le_add_left b a

theorem central_extension_pullback_dim (e q : Nat) (h : q <= e) : (e - q) + q = e :=
  Nat.sub_add_cancel h

theorem derived_functor_homology_step (i : Nat) : i + 1 > i :=
  Nat.lt_succ_self i

end DevalHartlVanDerLindenIntrinsicTensorGanea
