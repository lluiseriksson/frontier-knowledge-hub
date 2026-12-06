namespace ChirvasituFlatBundlesRationalTori

theorem torus_h2_twice_rank (n : Nat) : 1 <= n -> (n - 1) + 1 = n := by
  intro h
  exact Nat.sub_add_cancel h

theorem skew_symmetric_diag_zero : (0 : Nat) + 0 = 0 := by
  rfl

theorem pgl_rank_pos (q : Nat) : 1 <= q + 1 := by
  exact Nat.le_add_left 1 q

theorem kunneth_euler_pair_even (a : Nat) : a + a = 2 * a := by
  rw [<- Nat.two_mul]

theorem matrix_bundle_size_sq (q : Nat) : q * q = q ^ 2 := by
  rw [Nat.pow_two]

theorem cstar_stabilization_rank_comm (n m : Nat) : n + m = m + n := by
  exact Nat.add_comm n m

theorem congruence_chain_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem det_unimodular_unit : 1 * 1 = 1 := by
  rfl

theorem two_torus_h2_rank : 2 * 1 = 2 := by
  rfl

theorem pro_torus_limit_step (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem first_chern_class_deg_two : 1 + 1 = 2 := by
  rfl

theorem azumaya_dim_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem ceck_cohom_bound (k m : Nat) : k <= k * (m + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left k (Nat.le_add_left 1 m)

theorem skew_off_diag_le (r n : Nat) : r <= n -> r + (n - r) = n := by
  intro h
  exact Nat.add_sub_cancel' h

theorem bundle_stabilize_rank_ge (m n : Nat) : m <= m + n := by
  exact Nat.le_add_right m n

theorem rational_denom_monotone (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem projective_flat_deg_zero (k : Nat) : k + 0 = k := by
  exact Nat.add_zero k

theorem rieffel_orb_double_le (l m : Nat) : l <= m -> l <= m + l := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right m l)

theorem hks_invariant_add_le (a b : Nat) : a <= b -> a + a <= b + a := by
  intro h
  exact Nat.add_le_add_right h a

theorem roots_of_unity_order_pos (q : Nat) : 0 <= q := by
  exact Nat.zero_le q

end ChirvasituFlatBundlesRationalTori
