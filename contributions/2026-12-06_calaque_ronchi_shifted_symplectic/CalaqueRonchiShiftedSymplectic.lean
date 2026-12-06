namespace CalaqueRonchiShiftedSymplectic

theorem shift_cochain_index_assoc (n k m : Nat) : (k + n) + m = k + (n + m) := by
  exact Nat.add_assoc k n m

theorem one_term_shift_double (d : Nat) : 2 * d = d + d := by
  exact Nat.two_mul d

theorem lagrangian_half_dim (w : Nat) : (2 * w) - w = w := by
  rw [Nat.two_mul, Nat.add_sub_cancel]

theorem cotangent_shifted_dim (w : Nat) : w + w = 2 * w := by
  rw [← Nat.two_mul]

theorem critical_locus_euler_zero (h : Nat) : h - h = 0 := by
  exact Nat.sub_self h

theorem symmetric_wedge_shift_add (a b : Nat) : a + 1 + (b + 1) = (a + b) + 2 := by
  rw [Nat.add_assoc a 1 (b + 1), Nat.add_left_comm 1 b 1, ← Nat.add_assoc a b (1 + 1)]

theorem perfect_complex_bounds (a b : Nat) : a <= b -> a + b <= 2 * b := by
  intro h
  rw [Nat.two_mul]
  exact Nat.add_le_add_right h b

theorem aksz_transgression_drop (n k : Nat) : n <= k -> k - n + n = k := by
  intro h
  exact Nat.sub_add_cancel h

theorem de_rham_degree_shift (k : Nat) : (k + 1) - 1 = k := by
  exact Nat.add_sub_cancel k 1

theorem derived_intersection_add (v1 v2 : Nat) : v1 + v2 = v2 + v1 := by
  exact Nat.add_comm v1 v2

theorem hamiltonian_moment_dim (g x : Nat) : g <= g + x := by
  exact Nat.le_add_right g x

theorem courant_algebroid_two_shift : 1 + 1 = 2 := by
  rfl

theorem quasi_symplectic_one_shift : 0 + 1 = 1 := by
  rfl

theorem nondegenerate_rank_pos (w : Nat) : 1 <= w -> 2 <= 2 * w := by
  intro h
  exact Nat.mul_le_mul_left 2 h

theorem cohomology_nullity_eq (rk dim h : Nat) : rk + h = dim -> dim - rk = h := by
  intro hx
  rw [← hx, Nat.add_sub_cancel_left]

theorem bilinear_pairing_sym (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem exterior_power_deg_shift (m : Nat) : (m + 2) - 2 = m := by
  exact Nat.add_sub_cancel m 2

theorem isotropic_null_homotopy_step (k : Nat) : k + 0 = k := by
  exact Nat.add_zero k

theorem mapping_stack_euler_prod (d1 d2 : Nat) : (d1 + 1) * (d2 + 1) >= 1 := by
  exact Nat.mul_pos (Nat.succ_pos d1) (Nat.succ_pos d2)

theorem stack_quotient_shift_inv (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

end CalaqueRonchiShiftedSymplectic
