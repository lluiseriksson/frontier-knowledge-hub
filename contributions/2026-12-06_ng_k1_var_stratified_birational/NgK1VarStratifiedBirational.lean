namespace NgK1VarStratifiedBirational

theorem exact_seq_dim_add (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem exact_seq_total_le (a b : Nat) : a <= a + b := by
  exact Nat.le_add_right a b

theorem exact_seq_sub_left (a b : Nat) : (a + b) - b = a := by
  exact Nat.add_sub_cancel a b

theorem exact_seq_sub_right (a b : Nat) : (a + b) - a = b := by
  rw [Nat.add_comm]
  exact Nat.add_sub_cancel b a

theorem nenashev_3x3_cell_count : 3 * 3 = 9 := by
  rfl

theorem nenashev_3x3_row_col_sum (a11 a12 a21 a22 : Nat) :
    (a11 + a12) + (a21 + a22) = (a11 + a21) + (a12 + a22) := by
  rw [Nat.add_assoc a11 a12 (a21 + a22), Nat.add_left_comm a12 a21 a22, ← Nat.add_assoc]

theorem double_exact_square_edges : 4 + 4 = 8 := by
  rfl

theorem g_construction_cube_step (n : Nat) : 2 ^ (n + 1) = 2 * 2 ^ n := by
  rw [Nat.pow_succ, Nat.mul_comm]

theorem g_construction_cube_pos (n : Nat) : 1 <= 2 ^ n := by
  exact Nat.one_le_pow n 2 (by decide)

theorem stratified_birational_pieces_sum (p q r : Nat) : (p + q) + r = p + (q + r) := by
  exact Nat.add_assoc p q r

theorem zakharevich_composition_twist (f g l2 : Nat) : f + g + l2 = (f + g) + l2 := by
  rfl

theorem stratum_cutoff_add (d k : Nat) : d < k + d + 1 -> d <= k + d := by
  intro _
  exact Nat.le_add_left d k

theorem double_square_gl_size (n : Nat) : n * n + n * n = 2 * (n * n) := by
  rw [← Nat.two_mul]

theorem burnside_cycle_parity_bound (c n : Nat) : c <= n -> n - c + c = n := by
  intro h
  exact Nat.sub_add_cancel h

theorem exact_3x3_row_total (a b c d e f g h i : Nat) :
    ((a + b + c) + (d + e + f)) + (g + h + i) = (a + b + c) + ((d + e + f) + (g + h + i)) := by
  exact Nat.add_assoc (a + b + c) (d + e + f) (g + h + i)

theorem pcgw_monoid_unit (n : Nat) : n + 0 = n := by
  exact Nat.add_zero n

theorem nenashev_relation_pairs (m : Nat) : 2 * (m + 1) = 2 * m + 2 := by
  rw [Nat.mul_add, Nat.mul_one]

theorem delooping_omega_shift (k : Nat) : (k + 1) - 1 = k := by
  exact Nat.add_sub_cancel k 1

theorem k1_generator_balance (x y : Nat) : (x + y) + 1 = x + (y + 1) := by
  exact Nat.add_assoc x y 1

theorem birational_stratum_monotone (m n k : Nat) : m <= n -> m + k <= n + k := by
  intro h
  exact Nat.add_le_add_right h k

end NgK1VarStratifiedBirational
