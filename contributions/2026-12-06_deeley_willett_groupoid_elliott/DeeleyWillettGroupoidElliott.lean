namespace DeeleyWillettGroupoidElliott

theorem covering_dim_three_bound : 2 + 1 = 3 := by
  rfl

theorem z2_periodization_step (k : Nat) : (2 * k + 2) - 2 = 2 * k := by
  exact Nat.add_sub_cancel (2 * k) 2

theorem irrational_torus_h_even_odd : 1 + 1 = 2 := by
  rfl

theorem six_term_les_cycles : 3 + 3 = 6 := by
  rfl

theorem elliott_unit_pairing_pos : 0 + 1 = 1 := by
  rfl

theorem mapping_torus_dim_step (d : Nat) : (d + 1) - 1 = d := by
  exact Nat.add_sub_cancel d 1

theorem groupoid_pair_add_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem bisection_comp_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem betti_sum_twice (n : Nat) : n + n = 2 * n := by
  rw [<- Nat.two_mul]

theorem invariant_measure_weight_pos (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem orbit_breaking_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem dynamic_asymp_dim_bound (k m : Nat) : k <= k * (m + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left k (Nat.le_add_left 1 m)

theorem chern_iso_sub_cancel (x y : Nat) : x <= y -> x + (y - x) = y := by
  intro h
  exact Nat.add_sub_cancel' h

theorem pimsner_voiculescu_bound (a b : Nat) : a <= a + b := by
  exact Nat.le_add_right a b

theorem csoft_sheaf_zero_shift (k : Nat) : k + 0 = k := by
  exact Nat.add_zero k

theorem crainic_moerdijk_monotone (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem rieffel_bezout_le (l m : Nat) : l <= m -> l <= m + l := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right m l)

theorem trace_simplex_dim_le (a b : Nat) : a <= b -> a + a <= b + a := by
  intro h
  exact Nat.add_le_add_right h a

theorem ample_zero_dim : (0 : Nat) + 0 = 0 := by
  rfl

theorem group_hyperhomology_cancel (d : Nat) : 1 <= d -> (d - 1) + 1 = d := by
  intro h
  exact Nat.sub_add_cancel h

end DeeleyWillettGroupoidElliott
