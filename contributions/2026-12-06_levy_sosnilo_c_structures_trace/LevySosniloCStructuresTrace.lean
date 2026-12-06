namespace LevySosniloCStructuresTrace

theorem resolution_length_pos (n : Nat) : 1 <= n -> 1 <= n + 1 := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right n 1)

theorem width_zero_weighted : 0 + 0 = 0 := by
  rfl

theorem minus_one_connective_shift : 1 + 1 = 2 := by
  rfl

theorem square_zero_nilp_step (k : Nat) : 2 <= k -> k <= 2 * (k - 1) := by
  intro h
  rw [Nat.two_mul]
  have h1 : 1 <= k := Nat.le_trans (by decide : 1 <= 2) h
  have h2 : 1 <= k - 1 := Nat.le_sub_of_add_le h
  rw [<- Nat.sub_add_cancel h1]
  exact Nat.add_le_add_left h2 (k - 1)

theorem localizing_shift_step (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem cohomological_dim_add_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem exact_complex_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem pullback_dgm_bound (k t : Nat) : k <= k + t := by
  exact Nat.le_add_right k t

theorem kappa_small_step (k : Nat) : 1 <= k + 1 := by
  exact Nat.le_add_left 1 k

theorem weight_heart_zero (w : Nat) : w + 0 = w := by
  exact Nat.add_zero w

theorem nilpotent_ideal_power_mul (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem truncating_invar_rank_le (k m : Nat) : k <= k * (m + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left k (Nat.le_add_left 1 m)

theorem quotient_resolution_cancel (n : Nat) : 1 <= n -> (n - 1) + 1 = n := by
  intro h
  exact Nat.sub_add_cancel h

theorem connective_cover_shift (a b : Nat) : a <= b -> a + a <= b + a := by
  intro h
  exact Nat.add_le_add_right h a

theorem pro_p_width_bound (d m : Nat) : d <= m -> d <= m + d := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right m d)

theorem dgm_fiber_sub_cancel (x y : Nat) : x <= y -> x + (y - x) = y := by
  intro h
  exact Nat.add_sub_cancel' h

theorem cyclotomic_trace_rank (r : Nat) : r <= r + 1 := by
  exact Nat.le_add_right r 1

theorem stack_perf_generator (g : Nat) : 0 <= g := by
  exact Nat.zero_le g

theorem chromatic_height_double (n : Nat) : n + n = 2 * n := by
  rw [<- Nat.two_mul]

theorem alternating_step_two (k : Nat) : (k + 2) - 2 = k := by
  exact Nat.add_sub_cancel k 2

end LevySosniloCStructuresTrace
