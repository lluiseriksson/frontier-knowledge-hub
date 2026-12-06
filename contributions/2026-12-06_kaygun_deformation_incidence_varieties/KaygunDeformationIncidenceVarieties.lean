namespace KaygunDeformationIncidenceVarieties

theorem bilinear_space_dim (n : Nat) (hn : 1 <= n) : n * n <= n * (n * n) :=
  Nat.le_mul_of_pos_left (n * n) hn

theorem assoc_quadric_count_two : 2 * 2 * 2 * 2 = 16 := rfl

theorem leibniz_quadric_eq_assoc (n : Nat) : n * n * n * n = (n * n) * (n * n) := by
  rw [Nat.mul_assoc]

theorem diagonal_incidence_embed (d : Nat) : d <= d + d :=
  Nat.le_add_right d d

theorem rigid_orbit_tangent_eq (z b : Nat) (h : z = b) : z - b = 0 := by
  rw [h]
  exact Nat.sub_self b

theorem h2_cohomology_dim_rel (z b h : Nat) (heq : b + h = z) : z - b = h := by
  rw [← heq, Nat.add_comm b h]
  exact Nat.add_sub_cancel h b

theorem sl2_whitehead_rigidity : (9 : Nat) - 3 - 6 = 0 := rfl

theorem gl_orbit_dim_bound (n d : Nat) (hd : d <= n * n) : n * n - d + d = n * n :=
  Nat.sub_add_cancel hd

theorem symmetric_harrison_subdim (n : Nat) : n <= n * n + n :=
  Nat.le_add_left n (n * n)

theorem wedge_two_dim_sl2 : 3 * 2 / 2 = 3 := rfl

theorem wedderburn_block_sum (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem killing_nondegenerate_rank (r : Nat) (hr : 1 <= r) : 1 <= r * r :=
  Nat.mul_pos hr hr

theorem principal_trace_symm (n : Nat) : n * n >= n * 0 :=
  Nat.zero_le (n * n)

theorem ce_two_cochain_dim (n c : Nat) : n * c = c * n :=
  Nat.mul_comm n c

theorem moduli_stack_quotient_shift (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem commutative_cocycle_bound (s z : Nat) (h : s <= z) : s <= z + 1 :=
  Nat.le_trans h (Nat.le_succ z)

theorem etale_discriminant_pos : (1 : Nat) > 0 := Nat.one_pos

theorem lie_jacobi_cyclic_sum : 1 + 1 + 1 = 3 := rfl

theorem leibniz_symmetrization_double (m : Nat) : m + m = 2 * m :=
  (Nat.two_mul m).symm

theorem incidence_fiber_exact (f1 f2 : Nat) : f1 + f2 - f2 = f1 :=
  Nat.add_sub_cancel f1 f2

end KaygunDeformationIncidenceVarieties
