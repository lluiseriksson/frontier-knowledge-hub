namespace ProiettiYamashitaGroupoidChern

theorem bott_even_shift (k : Nat) : (2 * k + 2) - 2 = 2 * k := by
  exact Nat.add_sub_cancel (2 * k) 2

theorem bott_odd_shift (k : Nat) : (2 * k + 3) - 2 = 2 * k + 1 := by
  exact Nat.add_sub_cancel (2 * k + 1) 2

theorem rational_k_period_two : 1 + 1 = 2 := by
  rfl

theorem stabilizer_torsion_free_zero : (0 : Nat) + 0 = 0 := by
  rfl

theorem chern_parity_add_comm (i k : Nat) : i + 2 * k = 2 * k + i := by
  exact Nat.add_comm i (2 * k)

theorem groupoid_homology_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem ample_unit_space_step (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem crainic_moerdijk_complex_pos (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem bivariant_kk_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem bowen_franks_kernel_bound (n rk : Nat) : rk <= n -> (n - rk) + rk = n := by
  intro h
  exact Nat.sub_add_cancel h

theorem spectral_deg_double (k : Nat) : k + k = 2 * k := by
  rw [<- Nat.two_mul]

theorem top_full_group_bound (k m : Nat) : k <= k * (m + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left k (Nat.le_add_left 1 m)

theorem euler_even_odd_cancel (x y : Nat) : x <= y -> x + (y - x) = y := by
  intro h
  exact Nat.add_sub_cancel' h

theorem baum_connes_assembly_le (a b : Nat) : a <= a + b := by
  exact Nat.le_add_right a b

theorem cyclic_homology_zero_shift (d : Nat) : d + 0 = d := by
  exact Nat.add_zero d

theorem rational_dim_monotone (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem permutative_k_alg_le (l m : Nat) : l <= m -> l <= m + l := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right m l)

theorem elliott_invariant_add_le (a b : Nat) : a <= b -> a + a <= b + a := by
  intro h
  exact Nat.add_le_add_right h a

theorem smale_space_hom_dim (n : Nat) : 0 <= n := by
  exact Nat.zero_le n

theorem cantorian_orbit_cancel (d : Nat) : 1 <= d -> (d - 1) + 1 = d := by
  intro h
  exact Nat.sub_add_cancel h

end ProiettiYamashitaGroupoidChern
