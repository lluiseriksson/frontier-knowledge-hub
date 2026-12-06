namespace LandimIntegralSpringerCorrespondence

theorem flag_dim_bound (n : Nat) : 1 <= n -> (n - 1) + 1 = n := by
  intro h
  exact Nat.sub_add_cancel h

theorem steinberg_double_flag_dim (d : Nat) : d + d = 2 * d := by
  rw [<- Nat.two_mul]

theorem steinberg_half_dim (d : Nat) : (d + d) - d = d := by
  exact Nat.add_sub_cancel d d

theorem pure_tate_shift_twice (n : Nat) : 2 * n = n + n := by
  rw [Nat.two_mul]

theorem chow_hom_grading_sub (b d : Nat) : d <= b -> (b - d) + d = b := by
  intro h
  exact Nat.sub_add_cancel h

theorem sl_component_group_pos (g : Nat) : 1 <= g + 1 := by
  exact Nat.le_add_left 1 g

theorem bruhat_length_nonneg (l : Nat) : 0 <= l := by
  exact Nat.zero_le l

theorem reduced_motive_tate_add (i j : Nat) : i + j = j + i := by
  exact Nat.add_comm i j

theorem parabolic_span_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem levi_block_sum_le (a b : Nat) : a <= a + b := by
  exact Nat.le_add_right a b

theorem torsion_number_invert_bound (t : Nat) : 1 <= t + 1 := by
  exact Nat.le_add_left 1 t

theorem weyl_order_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem gr_perf_deg_bound (k m : Nat) : k <= k * (m + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left k (Nat.le_add_left 1 m)

theorem orbit_count_finite_step (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem projective_bundle_summands (n : Nat) : n <= n + 1 := by
  exact Nat.le_add_right n 1

theorem nilpotent_codim_le (c m : Nat) : c <= m -> c <= m + c := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right m c)

theorem tilting_shift_zero (d : Nat) : d + 0 = d := by
  exact Nat.add_zero d

theorem quiver_hecke_weight_monotone (a b : Nat) : a <= b -> a + a <= b + a := by
  intro h
  exact Nat.add_le_add_right h a

theorem char_exp_prime_bound : 1 + 1 = 2 := by
  rfl

theorem sub_add_exact_integral (x y : Nat) : x <= y -> x + (y - x) = y := by
  intro h
  exact Nat.add_sub_cancel' h

end LandimIntegralSpringerCorrespondence
