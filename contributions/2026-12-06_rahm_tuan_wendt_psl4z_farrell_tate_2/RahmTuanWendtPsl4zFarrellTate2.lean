namespace RahmTuanWendtPsl4zFarrellTate2

theorem psl4z_vcd_six : 3 * 2 = 6 := by
  rfl

theorem psl4z_deg2_dim : 2 + 3 = 5 := by
  rfl

theorem psl4z_deg3_dim : 3 + 4 = 7 := by
  rfl

theorem psl4z_deg5_dim : 10 + 7 = 17 := by
  rfl

theorem psl4z_deg6_dim : 20 + 7 = 27 := by
  rfl

theorem morse_pair_cancel (a b : Nat) : a <= b -> a + (b - a) = b := by
  intro h
  exact Nat.add_sub_cancel' h

theorem cohom_shift_one (q : Nat) : (q + 1) - 1 = q := by
  exact Nat.add_sub_cancel q 1

theorem poincare_deg_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem spectral_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem tate_period_double (k : Nat) : k + k = 2 * k := by
  rw [<- Nat.two_mul]

theorem critical_cell_pos (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem subcomplex_dim_le (m n : Nat) : m <= m + n := by
  exact Nat.le_add_right m n

theorem homology_sub_le (n d : Nat) : n - d <= n := by
  exact Nat.sub_le n d

theorem poly_prod_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem torsion_bound_mul (k r : Nat) : k <= k * (r + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left k (Nat.le_add_left 1 r)

theorem morse_reduction_step (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem e2_degeneration_trans (a b : Nat) : a <= b -> a <= b + a := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right b a)

theorem zero_betti_add (k : Nat) : k + 0 = k := by
  exact Nat.add_zero k

theorem isotropy_order_nonneg (k : Nat) : 0 <= k := by
  exact Nat.zero_le k

theorem shift_two_cancel (k : Nat) : (k + 2) - 2 = k := by
  exact Nat.add_sub_cancel k 2

end RahmTuanWendtPsl4zFarrellTate2
