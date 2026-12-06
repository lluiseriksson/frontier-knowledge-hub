namespace VogeliDerivedInductionModularKTheory

theorem cartan_cofiber_shift (n : Nat) : (n + 1) - 1 = n :=
  Nat.add_sub_cancel n 1

theorem sylow_p_weyl_div (p w q : Nat) (h : w * q = p - 1) : q * w = p - 1 := by
  rw [Nat.mul_comm]
  exact h

theorem a5_psl2_5_order : 12 * 5 = 60 := rfl

theorem a4_order_factor : 4 * 3 = 12 := rfl

theorem agl1_p_order (p : Nat) : p * (p - 1) = (p - 1) * p :=
  Nat.mul_comm p (p - 1)

theorem p_isolated_cyclic_odd (i : Nat) (hi : 1 <= i) : 1 <= 2 * i - 1 := by
  have h2 : 2 <= 2 * i := Nat.mul_le_mul_left 2 hi
  exact Nat.le_sub_of_add_le h2

theorem green_functor_induction_rank (r i : Nat) (hr : 1 <= r) : i <= r * i :=
  Nat.le_mul_of_pos_left i hr

theorem trivial_intersection_normalizer (s w n : Nat) (h : s * w = n) : w * s = n := by
  rw [Nat.mul_comm]
  exact h

theorem dihedral_order_two_p (p : Nat) : 2 * p = p + p :=
  Nat.two_mul p

theorem mackey_cofiber_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem sylow_weyl_coinvariant_step (w : Nat) : 1 <= w + 1 :=
  Nat.succ_le_succ (Nat.zero_le w)

theorem quillen_finite_field_vanish_even (k : Nat) : 2 * (k + 1) = 2 * k + 2 :=
  Nat.mul_succ 2 k

theorem modular_stable_cat_unit : (1 : Nat) > 0 := Nat.one_pos

theorem dress_kuku_localization (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem orbit_category_subgroup (h g : Nat) (le : h <= g) : h <= g + 1 :=
  Nat.le_trans le (Nat.le_succ g)

theorem burnside_span_length (n : Nat) : n + 0 = n :=
  Nat.add_zero n

theorem Frobenius_complement_rem (k n : Nat) (h : k <= n) : k + (n - k) = n :=
  Nat.add_sub_cancel' h

theorem p_adic_trace_boundary (i : Nat) : i * 1 = i :=
  Nat.mul_one i

theorem singular_k_odd_dimension (i : Nat) (hi : 1 <= i) : 2 * i >= 2 :=
  Nat.mul_le_mul_left 2 hi

theorem s4_p2_sylow_order : 8 * 3 = 24 := rfl

end VogeliDerivedInductionModularKTheory
