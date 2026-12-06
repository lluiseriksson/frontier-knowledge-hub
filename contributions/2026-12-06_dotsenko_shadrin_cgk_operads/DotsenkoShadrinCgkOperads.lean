namespace DotsenkoShadrinCgkOperads

theorem cgk_dim_two_points (d : Nat) : 1 <= d -> d * (2 - 1) - 1 + 1 = d := by
  intro h
  simpa [Nat.mul_one] using Nat.sub_add_cancel h

theorem cgk_deg_even_double (k : Nat) : (k + k) - k = k := by
  exact Nat.add_sub_cancel k k

theorem cgk_arity_diff_add (a b : Nat) : 1 <= a -> (a - 1) + b = a + b - 1 := by
  intro h
  exact (Nat.sub_add_comm h).symm

theorem hypercom_deg_nonneg_step (m : Nat) : (m + 1) - 1 = m := by
  exact Nat.add_sub_cancel m 1

theorem givental_order_block_step (d s : Nat) : (d * s + d) - d = d * s := by
  exact Nat.add_sub_cancel (d * s) d

theorem boolean_interval_pair_add (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem tree_depth_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem stanley_reisner_divisor_dim (d n : Nat) : 1 <= d * n -> (d * n - 1) + 1 = d * n := by
  intro h
  exact Nat.sub_add_cancel h

theorem fractional_order_numerator_pos (d : Nat) : 1 <= d + 1 := by
  exact Nat.le_add_left 1 d

theorem de_concini_procesi_mul_comm (d k : Nat) : d * k = k * d := by
  exact Nat.mul_comm d k

theorem homotopy_quotient_deg_add (k : Nat) : k + k = 2 * k := by
  rw [<- Nat.two_mul]

theorem koszul_dual_gravity_shift (d : Nat) : 2 * d = d + d := by
  rw [Nat.two_mul]

theorem operad_arity_bound (n : Nat) : 2 <= n -> 1 <= n := by
  intro h
  exact Nat.le_trans (by decide : 1 <= 2) h

theorem hyperplane_complement_rank (n : Nat) : n <= n + 1 := by
  exact Nat.le_add_right n 1

theorem tree_root_partition_parts (q : Nat) : 1 <= q -> 1 <= q + 1 := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right q 1)

theorem differential_order_monotone (s t : Nat) : s <= t -> s + 1 <= t + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem circle_action_weight_zero (w : Nat) : w + 0 = w := by
  exact Nat.add_zero w

theorem nested_set_size_le (k m : Nat) : k <= k * (m + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left k (Nat.le_add_left 1 m)

theorem moduli_dim_scale (d n : Nat) : n <= (d + 1) * n := by
  simpa [Nat.one_mul] using Nat.mul_le_mul_right n (Nat.le_add_left 1 d)

theorem trunc_rel_boundary_sub (x y : Nat) : x <= y -> x + (y - x) = y := by
  intro h
  exact Nat.add_sub_cancel' h

end DotsenkoShadrinCgkOperads
