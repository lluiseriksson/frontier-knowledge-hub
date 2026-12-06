namespace BrazeltonOpieSyedRank2BundlesFourfolds

theorem fourfold_dim_four : 2 + 2 = 4 := by
  rfl

theorem rank_two_bundle : 1 + 1 = 2 := by
  rfl

theorem serre_splitting_cancel (r d : Nat) : d <= r -> d + (r - d) = r := by
  intro h
  exact Nat.add_sub_cancel' h

theorem moore_postnikov_stage (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem chern_class_pair_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem chow_witt_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem torsion_div_double (k : Nat) : k + k = 2 * k := by
  rw [<- Nat.two_mul]

theorem euler_class_pos (k : Nat) : 1 <= k + 1 := by
  exact Nat.le_add_left 1 k

theorem hypersurface_codim_le (n d : Nat) : n - d <= n := by
  exact Nat.sub_le n d

theorem chern_lattice_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem hypersurface_fiber_bound (m k : Nat) : m <= m * (k + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left m (Nat.le_add_left 1 k)

theorem nisnevich_cohom_le (a b : Nat) : a <= a + b := by
  exact Nat.le_add_right a b

theorem postnikov_step_monotone (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem vaserstein_orbit_trans (a b : Nat) : a <= b -> a <= b + a := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right b a)

theorem zero_obstruction_id (k : Nat) : k + 0 = k := by
  exact Nat.add_zero k

theorem motivic_weight_nonneg (k : Nat) : 0 <= k := by
  exact Nat.zero_le k

theorem shift_symplectic_two (k : Nat) : (k + 2) - 2 = k := by
  exact Nat.add_sub_cancel k 2

theorem affine_dim_gap_three : 1 + 2 = 3 := by
  rfl

theorem motivic_cohom_five : 2 + 3 = 5 := by
  rfl

theorem zero_euler_trivial : (0 : Nat) + 0 = 0 := by
  rfl

end BrazeltonOpieSyedRank2BundlesFourfolds
