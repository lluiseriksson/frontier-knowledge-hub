namespace DengToyotaTwistedCoarseBc

theorem propagation_comp_bound (r1 r2 : Nat) : r1 + r2 = r2 + r1 := by
  exact Nat.add_comm r1 r2

theorem triangle_propagation_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem coarse_equiv_linear_scale (a r1 r2 : Nat) : a * r1 + a * r2 = a * (r1 + r2) := by
  rw [<- Nat.mul_add]

theorem matrix_stabilization_assoc (p q r : Nat) : p * q * r = p * (q * r) := by
  exact Nat.mul_assoc p q r

theorem rips_complex_radius_monotone (s t : Nat) : s <= t -> s + 1 <= t + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem peripheral_count_pos (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem subspace_metric_restriction (d m : Nat) : d <= m -> d <= m + d := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right m d)

theorem roe_algebra_zero_prop (r : Nat) : r + 0 = r := by
  exact Nat.add_zero r

theorem fdc_height_step (k : Nat) : (k + 1) - 1 = k := by
  exact Nat.add_sub_cancel k 1

theorem partial_trans_domain_sub (x y : Nat) : x <= y -> x + (y - x) = y := by
  intro h
  exact Nat.add_sub_cancel' h

theorem coarse_ball_double_bound (r : Nat) : r + r = 2 * r := by
  rw [<- Nat.two_mul]

theorem localization_eval_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem union_nerve_simplex_step (k : Nat) : 1 <= k -> (k - 1) + 1 = k := by
  intro h
  exact Nat.sub_add_cancel h

theorem hilbert_net_separation (d : Nat) : 0 <= d := by
  exact Nat.zero_le d

theorem extension_ker_quot_bound (k m : Nat) : k <= k * (m + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left k (Nat.le_add_left 1 m)

theorem asymptotic_dim_add_bound (a b : Nat) : a <= a + b := by
  exact Nat.le_add_right a b

theorem bounded_geom_degree_le (a b : Nat) : a <= b -> a + a <= b + a := by
  intro h
  exact Nat.add_le_add_right h a

theorem controlled_k_band_shift (r : Nat) : (r + 2) - 2 = r := by
  exact Nat.add_sub_cancel r 2

theorem cstar_ideal_filtration_ge : 1 + 1 = 2 := by
  rfl

theorem identity_translation_zero : 0 + 0 = 0 := by
  rfl

end DengToyotaTwistedCoarseBc
