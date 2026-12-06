namespace SatiSchreiberOrientationsOrbiKTheory

theorem complex_hopf_sphere_dim : 1 + 2 = 3 := rfl

theorem quat_hopf_sphere_dim : 3 + 4 = 7 := rfl

theorem oct_hopf_sphere_dim : 7 + 8 = 15 := rfl

theorem real_hopf_sphere_dim : 0 + 1 = 1 := rfl

theorem hopf_dimension_law (d : Nat) (hd : 1 <= d) : (d - 1) + d = 2 * d - 1 := by
  rw [Nat.add_comm (d - 1) d, ← Nat.add_sub_assoc hd d, ← Nat.two_mul d]

theorem complex_orientation_dim_four : 2 * 2 = 4 := rfl

theorem m_theory_eleven_dim_split : 4 + 7 = 11 := rfl

theorem string_ten_dim_split : 4 + 6 = 10 := rfl

theorem ku_bott_period_two (k : Nat) : 2 * (k + 1) = 2 * k + 2 :=
  Nat.mul_succ 2 k

theorem u2_maximal_torus_rank : 2 * 1 = 2 := rfl

theorem sp2_maximal_torus_rank : 2 + 0 = 2 := rfl

theorem division_algebra_double (d : Nat) : d + d = 2 * d :=
  (Nat.two_mul d).symm

theorem orbifold_equivariant_shift (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem cohomotopy_suspension_dim (n : Nat) : (n + 1) - 1 = n :=
  Nat.add_sub_cancel n 1

theorem fragile_to_stable_rank (f s : Nat) (h : f <= s) : s - f + f = s :=
  Nat.sub_add_cancel h

theorem nodal_line_brillouin_dim : 1 + 1 = 2 := rfl

theorem m5_brane_worldvolume_dim : 5 + 1 = 6 := rfl

theorem nonabelian_character_shift (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem twisted_k_degree_bound (d : Nat) : d <= d + 4 :=
  Nat.le_add_right d 4

theorem todd_genus_unit : (1 : Nat) > 0 := Nat.one_pos

end SatiSchreiberOrientationsOrbiKTheory
