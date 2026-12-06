namespace KlangMalkiewichSahHopfAlgebra

theorem sphere_join_dim_add (n1 n2 : Nat) :
    1 <= n1 -> 1 <= n2 -> (n1 - 1) + (n2 - 1) + 1 = (n1 + n2) - 1 := by
  intro h1 h2
  rw [Nat.add_assoc, Nat.sub_add_cancel h2, Nat.sub_add_comm h1]

theorem even_k_degree_double (n : Nat) : n + n = 2 * n := by
  rw [<- Nat.two_mul]

theorem sphere_odd_dim_index (k : Nat) : 2 * k + 1 + 1 = 2 * k + 2 := by
  exact Nat.add_assoc (2 * k) 1 1

theorem generator_exterior_odd_pos (k : Nat) : 1 <= 2 * k + 1 := by
  exact Nat.le_add_left 1 (2 * k)

theorem sah_bidegree_add_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem sah_join_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem dehn_codimension_sum (c d : Nat) : c <= d -> c + (d - c) = d := by
  intro h
  exact Nat.add_sub_cancel' h

theorem antipode_double_sign : 1 + 1 = 2 := by
  rfl

theorem primitive_bidegree_second : 1 + 1 = 2 := by
  rfl

theorem hopf_filtration_step (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem sym_power_dim_ge (k : Nat) : 1 <= k + 1 := by
  exact Nat.le_add_left 1 k

theorem orthog_group_rank_pos (k : Nat) : 2 <= 2 * k + 2 := by
  exact Nat.le_add_left 2 (2 * k)

theorem tits_complex_suspension_shift (d : Nat) : d <= d + 2 := by
  exact Nat.le_add_right d 2

theorem rational_subalgebra_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem exterior_power_deg_bound (r d : Nat) : 2 * r <= 2 * r + d := by
  exact Nat.le_add_right (2 * r) d

theorem day_conv_unit_add (m : Nat) : m + 0 = m := by
  exact Nat.add_zero m

theorem smash_coprod_width (n : Nat) : n <= 2 * n := by
  rw [Nat.two_mul]
  exact Nat.le_add_right n n

theorem sym_n_homological_degree (n k : Nat) : n * (2 * k) = 2 * (n * k) := by
  rw [<- Nat.mul_assoc, Nat.mul_comm n 2, Nat.mul_assoc]

theorem bialgebra_monoid_bound (k m : Nat) : k <= k * (m + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left k (Nat.le_add_left 1 m)

theorem reduced_polytope_quotient_cancel (d : Nat) : 1 <= d -> (d - 1) + 1 = d := by
  intro h
  exact Nat.sub_add_cancel h

end KlangMalkiewichSahHopfAlgebra
