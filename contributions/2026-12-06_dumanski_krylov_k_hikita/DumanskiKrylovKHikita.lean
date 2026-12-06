namespace DumanskiKrylovKHikita

theorem symplectic_cotangent_even (d : Nat) : d + d = 2 * d := by
  rw [<- Nat.two_mul]

theorem nakajima_half_dim (d : Nat) : (d + d) - d = d := by
  exact Nat.add_sub_cancel d d

theorem ade_d4_cartan_det : 2 * 4 - 4 = 4 := by
  rfl

theorem quiver_gauge_framing_comm (v w : Nat) : v + w = w + v := by
  exact Nat.add_comm v w

theorem weight_decomp_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem grassmann_complement_sub (k n : Nat) : k <= n -> (n - k) + k = n := by
  intro h
  exact Nat.sub_add_cancel h

theorem sl2_t_star_p1_dim : 2 * 1 * 1 = 2 := by
  rfl

theorem flavor_torus_rank_step (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem fixed_point_mult_pos (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem weyl_symmetric_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem chern_newton_bound (k m : Nat) : k <= k * (m + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left k (Nat.le_add_left 1 m)

theorem affine_grassmann_slice_sub (x y : Nat) : x <= y -> x + (y - x) = y := by
  intro h
  exact Nat.add_sub_cancel' h

theorem demazure_global_module_le (a b : Nat) : a <= a + b := by
  exact Nat.le_add_right a b

theorem factorization_fiber_zero (d : Nat) : d + 0 = d := by
  exact Nat.add_zero d

theorem quantized_coulomb_monotone (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem root_lattice_height_le (l m : Nat) : l <= m -> l <= m + l := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right m l)

theorem poisson_deform_step (a b : Nat) : a <= b -> a + a <= b + a := by
  intro h
  exact Nat.add_le_add_right h a

theorem kirwan_surjection_nonneg (k : Nat) : 0 <= k := by
  exact Nat.zero_le k

theorem coulomb_slice_codim_cancel (d : Nat) : 1 <= d -> (d - 1) + 1 = d := by
  intro h
  exact Nat.sub_add_cancel h

theorem three_d_mirror_pair_add : 1 + 1 = 2 := by
  rfl

end DumanskiKrylovKHikita
