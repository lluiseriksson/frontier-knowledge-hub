namespace BantelmannIncompleteSegalLoopSpaces

theorem catalan_c1_transfer : 1 + 1 = 2 := rfl

theorem catalan_c2_transfer : 2 + 3 = 5 := rfl

theorem catalan_c3_transfer : 5 + 9 = 14 := rfl

theorem c6_transfer_count : 4 + 5 = 9 := rfl

theorem representation_sphere_add (v w : Nat) : v + w = w + v :=
  Nat.add_comm v w

theorem indexing_system_chain (t i c : Nat) (h1 : t <= i) (h2 : i <= c) : t <= c :=
  Nat.le_trans h1 h2

theorem segal_map_admissible_pos (n : Nat) : 1 <= n + 1 :=
  Nat.succ_le_succ (Nat.zero_le n)

theorem universe_isotropy_subset (f g : Nat) (h : f <= g) : f + (g - f) = g :=
  Nat.add_sub_cancel' h

theorem orthogonal_spectrum_suspend (v w u : Nat) : (v + w) + u = v + (w + u) :=
  Nat.add_assoc v w u

theorem positive_omega_shift (n : Nat) : (n + 1) - 1 = n :=
  Nat.add_sub_cancel n 1

theorem normed_permutative_arity (a b : Nat) (hb : 1 <= b) : a <= a * b :=
  Nat.le_mul_of_pos_right a hb

theorem disk_like_restriction_bound (h g : Nat) (le : h <= g) : h <= g + 1 :=
  Nat.le_trans le (Nat.le_succ g)

theorem gamma_space_unit_rank : (1 : Nat) > 0 := Nat.one_pos

theorem fixed_point_connective_dim (d : Nat) : d + 0 = d :=
  Nat.add_zero d

theorem coinduction_index_mul (m n : Nat) : m * n = n * m :=
  Nat.mul_comm m n

theorem double_universe_dim (v : Nat) : 2 * v = v + v :=
  Nat.two_mul v

theorem group_completion_step (k : Nat) : k + 2 - 2 = k :=
  Nat.add_sub_cancel k 2

theorem rubin_saturated_lattice_pos (k : Nat) (hk : 1 <= k) : 1 <= k * k :=
  Nat.mul_pos hk hk

theorem incomplete_machine_rank (r : Nat) : r * 1 = r :=
  Nat.mul_one r

theorem transfer_system_edge_bound (a b : Nat) : a <= a + b :=
  Nat.le_add_right a b

end BantelmannIncompleteSegalLoopSpaces
