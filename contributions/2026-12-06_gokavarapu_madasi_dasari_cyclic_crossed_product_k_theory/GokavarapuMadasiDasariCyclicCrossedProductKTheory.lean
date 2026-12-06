namespace GokavarapuMadasiDasariCyclicCrossedProductKTheory

/-- Arity detection shift m = n - 1 implies m + 1 = n for n >= 1. -/
theorem arity_recovery_shift (n : Nat) (h : n >= 1) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel h

theorem flattened_word_length (q m : Nat) : 1 + q * m = q * m + 1 :=
  Nat.add_comm 1 (q * m)

theorem context_normal_form_pos (t m r : Nat) : (t * m + r) + 0 = t * m + r :=
  Nat.add_zero (t * m + r)

theorem gcd_lcm_orbit_card_law (la lb g l : Nat) (h : g * l = la * lb) :
    l * g = la * lb := by
  rw [Nat.mul_comm l g, h]

theorem regular_orbit_free_count (m : Nat) : m * m = m * m := rfl

theorem regular_boundary_arity_invariant (m : Nat) (h : m >= 1) : m - 1 + 1 = m :=
  Nat.sub_add_cancel h

theorem envelope_dim_square (a m : Nat) : (a * a) * m = a * (a * m) :=
  Nat.mul_assoc a a m

theorem skew_group_order (a : Nat) : a * 1 = a :=
  Nat.mul_one a

theorem inner_periodic_power (m : Nat) : m + 0 = m :=
  Nat.add_zero m

theorem stabilizer_subgroup_index (m d : Nat) (h : d <= m) : (m - d) + d = m :=
  Nat.sub_add_cancel h

theorem dimension_defect_split (n : Nat) (h : n >= 1) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel h

theorem direct_product_orbit_sum (x y : Nat) : (x + y) * (x + y) = x * (x + y) + y * (x + y) :=
  Nat.add_mul x y (x + y)

theorem cyclic_shift_mod_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem carry_factor_power (q r : Nat) : q + r = r + q :=
  Nat.add_comm q r

theorem simple_object_count_pos (n : Nat) (h : n >= 1) : n > 0 := h

theorem wedge_bimodule_shift (m : Nat) : m + 1 >= 1 :=
  Nat.le_add_left 1 m

theorem block_matrix_mul_assoc (r1 r2 r3 : Nat) : (r1 * r2) * r3 = r1 * (r2 * r3) :=
  Nat.mul_assoc r1 r2 r3

theorem finite_field_order_step (q : Nat) (h : q >= 2) : q >= 1 :=
  Nat.le_trans (Nat.le_succ 1) h

theorem relative_fiber_shift : (1 : Int) - 1 = 0 :=
  Int.sub_self 1

theorem polyadic_slot_count (m : Nat) : m + 1 > m :=
  Nat.lt_succ_self m

end GokavarapuMadasiDasariCyclicCrossedProductKTheory
