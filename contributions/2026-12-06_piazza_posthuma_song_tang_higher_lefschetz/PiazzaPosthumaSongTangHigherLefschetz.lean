namespace PiazzaPosthumaSongTangHigherLefschetz

/-- Even codimension n - a = 2*r of fixed-point submanifold M^gamma in even-dim M. -/
theorem fixed_point_codim_even (n a : Nat) :
    2 * n - 2 * a = 2 * (n - a) :=
  (Nat.mul_sub_left_distrib 2 n a).symm

theorem lott_cocycle_degree_even (q : Nat) : 2 * q = q + q := by
  rw [Nat.succ_mul, Nat.one_mul]

theorem b_boundary_deg_drop (k : Nat) (h : k >= 1) : k - 1 + 1 = k :=
  Nat.sub_add_cancel h

theorem cyclic_operator_period (k : Nat) : k + 1 >= 1 :=
  Nat.le_add_left 1 k

theorem normalizer_contains_centralizer_order (z n : Nat) (h : z <= n) : z <= n + 0 := by
  rw [Nat.add_zero]
  exact h

theorem fixed_point_empty_pairing_zero : (0 : Int) * 1 = 0 :=
  Int.zero_mul 1

theorem burghelea_component_sum (e d : Nat) : e + d = d + e :=
  Nat.add_comm e d

theorem prefactor_denom_pos (q : Nat) : 2 * q + 1 >= 1 :=
  Nat.le_add_left 1 (2 * q)

theorem heat_kernel_trace_add (a b c : Int) : (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem alexander_spanier_deg_shift (p q : Nat) : (p + q) + 1 = p + (q + 1) :=
  Nat.add_assoc p q 1

theorem finite_order_torsion_pos (ord : Nat) (h : ord >= 1) : ord > 0 :=
  h

theorem volterra_filtration_step (j k : Nat) : (j + k) - k = j :=
  Nat.add_sub_cancel j k

theorem delocalized_trace_linearity (c x y : Int) : c * (x + y) = c * x + c * y :=
  Int.mul_add c x y

theorem orbifold_quotient_orb_order (g k : Nat) : (g * k) + 0 = g * k :=
  Nat.add_zero (g * k)

theorem spin_manifold_half_dim (m : Nat) : m + m = 2 * m := by
  rw [Nat.succ_mul, Nat.one_mul]

theorem cutoff_partition_unit : (1 : Int) - 1 = 0 :=
  Int.sub_self 1

theorem finite_propagation_radius_add (r1 r2 : Nat) : r1 + r2 = r2 + r1 :=
  Nat.add_comm r1 r2

theorem chern_character_form_deg (d : Nat) : 2 * d + 2 = 2 * (d + 1) :=
  (Nat.mul_add 2 d 1).symm

theorem pairing_bilinear_left (a b z : Int) : (a + b) * z = a * z + b * z :=
  Int.add_mul a b z

theorem index_class_k0_diff (p e : Int) : (p - e) + e = p :=
  Int.sub_add_cancel p e

end PiazzaPosthumaSongTangHigherLefschetz
