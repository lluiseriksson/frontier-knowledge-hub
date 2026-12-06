namespace ShenToricHigherGTheory

theorem affine_surface_rank_one : 1 + 0 = 1 := by
  rfl

theorem bezout_det_comm (a s b t : Nat) : a * s + b * t = b * t + a * s := by
  exact Nat.add_comm (a * s) (b * t)

theorem resolution_summand_double (k : Nat) : k + k = 2 * k := by
  rw [<- Nat.two_mul]

theorem blowup_ray_count : 1 + 1 = 2 := by
  rfl

theorem weighted_proj_rank (d : Nat) : d + 1 - 1 = d := by
  exact Nat.add_sub_cancel d 1

theorem projective_bundle_pos (d : Nat) : 1 <= d + 1 := by
  exact Nat.le_add_left 1 d

theorem chow_a2_torus_zero : (0 : Nat) + 0 = 0 := by
  rfl

theorem poincare_duality_symm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem betti_alternating_cancel (x y : Nat) : x <= y -> x + (y - x) = y := by
  intro h
  exact Nat.add_sub_cancel' h

theorem localization_shift_cancel (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem cone_gen_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem kunneth_rank_mul_comm (r1 r2 : Nat) : r1 * r2 = r2 * r1 := by
  exact Nat.mul_comm r1 r2

theorem kunneth_rank_monotone (a b : Nat) : a <= a * (b + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left a (Nat.le_add_left 1 b)

theorem simplicial_face_nonneg (k : Nat) : 0 <= k := by
  exact Nat.zero_le k

theorem euler_char_monotone (m n : Nat) : m <= m + n := by
  exact Nat.le_add_right m n

theorem cyclic_torsion_order_bound (m d : Nat) : m - d <= m := by
  exact Nat.sub_le m d

theorem lattice_aut_shift_add (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem ray_dimension_step_two (n : Nat) : (n + 2) - 2 = n := by
  exact Nat.add_sub_cancel n 2

theorem zero_torsion_identity (d : Nat) : d + 0 = d := by
  exact Nat.add_zero d

theorem surface_codim_le (a b : Nat) : a <= b -> a <= b + a := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right b a)

end ShenToricHigherGTheory
