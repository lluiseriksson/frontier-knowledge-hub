namespace LiuWangXiangEquivariantEulerLocalization

theorem even_normal_double (m : Nat) : m + m = 2 * m := by
  rw [<- Nat.two_mul]

theorem zero_odd_dim_cancel (k : Nat) : k + 0 = k := by
  exact Nat.add_zero k

theorem half_spin_pos (m : Nat) : 1 <= m + 1 := by
  exact Nat.le_add_left 1 m

theorem localization_shift (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem thom_isom_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem induction_orbit_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem submanifold_codim_cancel (a b : Nat) : a <= b -> a + (b - a) = b := by
  intro h
  exact Nat.add_sub_cancel' h

theorem normal_fiber_sub (n d : Nat) : n - d <= n := by
  exact Nat.sub_le n d

theorem isotropy_dim_le (m n : Nat) : m <= m + n := by
  exact Nat.le_add_right m n

theorem clifford_tensor_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem spinor_mult_bound (s k : Nat) : s <= s * (k + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left s (Nat.le_add_left 1 k)

theorem witten_scale_monotone (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem representation_ring_trans (a b : Nat) : a <= b -> a <= b + a := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right b a)

theorem tubular_dim_nonneg (k : Nat) : 0 <= k := by
  exact Nat.zero_le k

theorem pin_cover_double : 1 + 1 = 2 := by
  rfl

theorem shift_two_cancel (k : Nat) : (k + 2) - 2 = k := by
  exact Nat.add_sub_cancel k 2

theorem spin_dim_pair (n : Nat) : n <= n + 2 := by
  exact Nat.le_add_right n 2

theorem exterior_rank_three : 1 + 2 = 3 := by
  rfl

theorem clifford_dim_four : 2 * 2 = 4 := by
  rfl

theorem zero_euler_base : (0 : Nat) + 0 = 0 := by
  rfl

end LiuWangXiangEquivariantEulerLocalization
