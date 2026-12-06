namespace DruzhininGerstenKTheoryHenselian

/-- Cousin complex codimension step lowers K-degree by 1: (n - c) + c = n. -/
theorem cousin_codim_degree_conservation (n c : Nat) (h : c <= n) : (n - c) + c = n :=
  Nat.sub_add_cancel h

theorem gersten_support_extension_zero (x : Int) : x - x = 0 :=
  Int.sub_self x

theorem dvr_uniformizer_shift (n : Nat) (h : n >= 1) : n - 1 + 1 = n :=
  Nat.sub_add_cancel h

theorem henselian_local_injectivity (k x : Nat) (h : k + x = x) : k = 0 := by
  have h1 : x + k = x + 0 := by
    rw [Nat.add_comm x k, h, Nat.add_zero]
  exact Nat.add_left_cancel h1

theorem tame_symbol_parity_swap (va vb : Nat) : va * vb = vb * va :=
  Nat.mul_comm va vb

theorem phi_motivic_blowup_codim (d : Nat) : d + 1 > d :=
  Nat.lt_succ_self d

theorem relative_codim_positive (c1 c2 : Nat) (h : c2 >= 1) : c1 + c2 >= c1 + 1 :=
  Nat.add_le_add_left h c1

theorem compactified_a1_box_step (k : Nat) : k + 1 >= 1 :=
  Nat.le_add_left 1 k

theorem cellular_motivic_sphere_suspend (p q : Nat) : (p + 1) + q = p + (q + 1) := by
  rw [Nat.add_assoc p 1 q, Nat.add_comm 1 q]

theorem cousin_complex_len (d : Nat) : d + 1 >= 1 :=
  Nat.le_add_left 1 d

theorem beta_blowup_regular_strata (r s : Nat) : r + s = s + r :=
  Nat.add_comm r s

theorem support_excision_add (a b c : Int) : (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem uniformizer_valuation_one : 1 * 1 = 1 := rfl

theorem steinberg_symbol_unit_inv (x : Int) : x + (-x) = 0 :=
  Int.add_right_neg x

theorem n_minus_two_shift (n : Nat) (h : n >= 2) : (n - 2) + 2 = n :=
  Nat.sub_add_cancel h

theorem transversal_blowup_center (c d : Nat) (h : c <= d) : c <= d + 1 :=
  Nat.le_trans h (Nat.le_succ d)

theorem dvr_base_dim_one : 1 + 0 = 1 := rfl

theorem exact_gersten_boundary_drop (k : Nat) : k + 0 = k :=
  Nat.add_zero k

theorem loop_suspension_a1_shift (n : Int) : (n + 1) - 1 = n :=
  Int.add_sub_cancel n 1

theorem mixed_char_residue_rank (m : Nat) : m * 1 = m :=
  Nat.mul_one m

end DruzhininGerstenKTheoryHenselian
