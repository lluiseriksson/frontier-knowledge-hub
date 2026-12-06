namespace JerezEpsilonStronglyGradedHomology

theorem graded_degree_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem hochschild_chain_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem partial_action_shift (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem conjugacy_class_cancel (a b : Nat) : a <= b -> a + (b - a) = b := by
  intro h
  exact Nat.add_sub_cancel' h

theorem centralizer_double (k : Nat) : k + k = 2 * k := by
  rw [<- Nat.two_mul]

theorem bar_degree_pos (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem filtration_step_le (p q : Nat) : p <= p + q := by
  exact Nat.le_add_right p q

theorem spectral_page_sub (n r : Nat) : n - r <= n := by
  exact Nat.sub_le n r

theorem orbit_stabilizer_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem group_order_bound (g k : Nat) : g <= g * (k + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left g (Nat.le_add_left 1 k)

theorem globalization_monotone (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem homology_dim_trans (a b : Nat) : a <= b -> a <= b + a := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right b a)

theorem zero_component_id (k : Nat) : k + 0 = k := by
  exact Nat.add_zero k

theorem grading_index_nonneg (k : Nat) : 0 <= k := by
  exact Nat.zero_le k

theorem shift_two_cancel (k : Nat) : (k + 2) - 2 = k := by
  exact Nat.add_sub_cancel k 2

theorem e2_page_two : 1 + 1 = 2 := by
  rfl

theorem dihedral_d4_order : 2 * 4 = 8 := by
  rfl

theorem partial_unit_step (n : Nat) : n <= n + 2 := by
  exact Nat.le_add_right n 2

theorem lorenz_pair_three : 1 + 2 = 3 := by
  rfl

theorem zero_bar_base : (0 : Nat) + 0 = 0 := by
  rfl

end JerezEpsilonStronglyGradedHomology
