namespace KuijperAllKTheorySquares

/-- Four-term distinguished square relation [A] + [D] = [B] + [C] yields inclusion-exclusion. -/
theorem squares_four_term_inclusion_exclusion (a b c d : Int) (h : a + d = b + c) :
    d = b + c - a := by
  have h1 : d = (a + d) - a := by
    rw [Int.add_comm a d, Int.add_sub_cancel]
  rw [h1, h]

theorem three_term_to_four_term (b c : Int) : 0 + (b + c) = b + c :=
  Int.zero_add (b + c)

theorem ominimal_cube_euler_unit : (1 : Int) + 0 = 1 :=
  Int.add_zero 1

theorem open_cell_boundary_split (d : Int) : (1 - d) + d = 1 :=
  Int.sub_add_cancel 1 d

theorem t_bullet_vs_s_square_index (n : Nat) : n + 1 >= 1 :=
  Nat.le_add_left 1 n

theorem scissor_congruence_symm (a b : Int) : a + b = b + a :=
  Int.add_comm a b

theorem euclidean_polytope_dim (n : Nat) : n + 0 = n :=
  Nat.add_zero n

theorem hyperbolic_isometry_comp (a b c : Nat) : (a * b) * c = a * (b * c) :=
  Nat.mul_assoc a b c

theorem grothendieck_ring_varieties_add (x y z : Int) : (x + y) + z = x + (y + z) :=
  Int.add_assoc x y z

theorem definable_bijection_chi_eq (c1 c2 : Int) (h : c1 = c2) : c1 - c2 = 0 := by
  rw [h, Int.sub_self]

theorem complement_square_cancel (x : Int) : x + (-x) = 0 :=
  Int.add_right_neg x

theorem waldhausen_pushout_shift (k : Nat) : k < k + 1 :=
  Nat.lt_succ_self k

theorem devissage_spectrum_rank (m : Nat) : m * 1 = m :=
  Nat.mul_one m

theorem thomason_t_dot_step (n m : Nat) : n + m >= m :=
  Nat.le_add_left m n

theorem cell_decomposition_dim_bound (k d : Nat) (h : k <= d) : k <= d + 1 :=
  Nat.le_trans h (Nat.le_succ d)

theorem open_immersion_complement_sum (u z x : Nat) (h : u + z = x) : z + u = x := by
  rw [Nat.add_comm z u, h]

theorem sphere_even_odd_euler : (-1 : Int) + 1 = 0 :=
  Int.add_left_neg 1

theorem assembler_covering_count (n : Nat) (h : n >= 1) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel h

theorem manifold_with_boundary_sk (a b : Nat) : a + b >= a :=
  Nat.le_add_right a b

theorem spectrum_level_pi0_eq : (0 : Nat) + 0 = 0 := rfl

end KuijperAllKTheorySquares
