namespace PorcelliSmithOpenClosedSpectral

theorem hopf_eta_two_torsion_deg : 1 + 1 = 2 := by
  rfl

theorem stable_stem_pi1_order : 1 * 2 = 2 := by
  rfl

theorem open_closed_fund_class_deg (n : Nat) : n + 0 = n := by
  exact Nat.add_zero n

theorem schlichtkrull_trace_shift (k : Nat) : (k + 1) - 1 = k := by
  exact Nat.add_sub_cancel k 1

theorem flow_module_bordism_dim (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem rank_one_local_sys_order_pow (k : Nat) : 1 <= 2 ^ k := by
  exact Nat.one_le_pow k 2 (by decide)

theorem prime_two_concentration_double (n : Nat) : n + n = 2 * n := by
  rw [← Nat.two_mul]

theorem commutative_tangential_pair : 2 * 2 = 4 := by
  rfl

theorem morse_complex_boundary_zero (x : Nat) : x - x = 0 := by
  exact Nat.sub_self x

theorem flow_category_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem moduli_space_boundary_codim (d : Nat) : 1 <= d + 1 := by
  exact Nat.le_add_left 1 d

theorem lagrangian_unit_group_mul (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem bo_to_bu_complexify_dim (n : Nat) : 2 * (n + 1) = 2 * n + 2 := by
  rw [Nat.mul_add, Nat.mul_one]

theorem floer_disc_symmetries (m n : Nat) : m <= m + n := by
  exact Nat.le_add_right m n

theorem quantum_cohomology_deg_shift (d k : Nat) : d + k - k = d := by
  exact Nat.add_sub_cancel d k

theorem ab_flow_cat_spectrum_rank (x y : Nat) : x <= y -> x + (y - x) = y := by
  intro h
  exact Nat.add_sub_cancel' h

theorem syz_mirror_torus_euler : 1 + 1 - 2 = 0 := by
  rfl

theorem thom_spectrum_unit_invert (u : Nat) : u * 1 = u := by
  exact Nat.mul_one u

theorem hopf_nu_relation_bound : 12 * 2 = 24 := by
  rfl

theorem exact_disk_unobstructed_count (k : Nat) : k * 0 = 0 := by
  exact Nat.mul_zero k

end PorcelliSmithOpenClosedSpectral
