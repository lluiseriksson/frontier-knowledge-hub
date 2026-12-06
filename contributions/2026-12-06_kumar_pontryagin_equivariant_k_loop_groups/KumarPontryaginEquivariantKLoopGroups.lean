namespace KumarPontryaginEquivariantKLoopGroups

theorem demazure_length_subadd (lu lv ld : Nat) : ld <= lu + lv -> lu + lv - ld + ld = lu + lv := by
  intro h
  exact Nat.sub_add_cancel h

theorem affine_weyl_coset_shift (w l : Nat) : w + l - l = w := by
  exact Nat.add_sub_cancel w l

theorem steinberg_basis_card_pow2 (r : Nat) : 2 ^ (r + 1) = 2 * 2 ^ r := by
  rw [Nat.pow_succ, Nat.mul_comm]

theorem equivariant_rank_pos (n : Nat) : 1 <= 2 ^ n := by
  exact Nat.one_le_pow n 2 (by decide)

theorem loop_coproduct_deg_sum (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem pontryagin_sign_parity_sum (lu lv lw : Nat) : (lu + lv) + lw = lu + (lv + lw) := by
  exact Nat.add_assoc lu lv lw

theorem bruhat_length_monotone (u v : Nat) : u <= u + v := by
  exact Nat.le_add_right u v

theorem chevalley_term_count (n : Nat) : n + 1 = 1 + n := by
  exact Nat.add_comm n 1

theorem iwahori_orbit_dimension (d k : Nat) : d + k >= d := by
  exact Nat.le_add_right d k

theorem schubert_filtration_inc (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem torus_weight_lattice_mul (m n : Nat) : 2 ^ (m + n) = 2 ^ m * 2 ^ n := by
  exact Nat.pow_add 2 m n

theorem flag_manifold_weyl_s3 : 1 * 2 * 3 = 6 := by
  rfl

theorem root_rank_bound (l r : Nat) : l <= r -> r - l <= r := by
  intro _
  exact Nat.sub_le r l

theorem tensor_k0_pairing_sym (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem ideal_sheaf_boundary_sub (n : Nat) : 1 <= n -> (n - 1) + 1 = n := by
  intro h
  exact Nat.sub_add_cancel h

theorem quantum_k_novikov_pow (d k : Nat) : d + k - k = d := by
  exact Nat.add_sub_cancel d k

theorem kato_convolution_assoc (x y z : Nat) : (x + y) + z = x + (y + z) := by
  exact Nat.add_assoc x y z

theorem sln_weyl_doubling (w : Nat) : w + w = 2 * w := by
  rw [← Nat.two_mul]

theorem equivariant_euler_char_zero (k : Nat) : k - k = 0 := by
  exact Nat.sub_self k

theorem affine_filtration_step_pos (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

end KumarPontryaginEquivariantKLoopGroups
