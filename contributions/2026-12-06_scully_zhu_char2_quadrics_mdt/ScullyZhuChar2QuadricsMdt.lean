namespace ScullyZhuChar2QuadricsMdt

theorem dim_type_rs_split (r s : Nat) : 2 * r + s = r + r + s := by
  rw [Nat.two_mul, Nat.add_assoc]

theorem completion_dim_expand (r s : Nat) : 2 * (r + s) = 2 * r + 2 * s := by
  rw [Nat.mul_add]

theorem completion_dim_ge_form_dim (r s : Nat) : 2 * r + s <= 2 * (r + s) := by
  rw [Nat.mul_add]
  apply Nat.add_le_add_left
  rw [Nat.two_mul]
  exact Nat.le_add_right s s

theorem completion_complement_dim (r s : Nat) : 2 * (r + s) - (2 * r + s) = s := by
  rw [Nat.mul_add, Nat.two_mul s, ← Nat.add_assoc, Nat.add_sub_cancel_left]

theorem quasilinear_part_from_dim (r s : Nat) : (2 * r + s) - 2 * r = s := by
  rw [Nat.add_comm (2 * r) s, Nat.add_sub_cancel]

theorem nonsingular_part_from_dim (r s : Nat) : (2 * r + s) - s = 2 * r := by
  exact Nat.add_sub_cancel (2 * r) s

theorem anisotropic_form_double_type (r s : Nat) : 2 * (2 * r + s) = 4 * r + 2 * s := by
  rw [Nat.mul_add, ← Nat.mul_assoc]

theorem type_r_zero_even (r : Nat) : 2 * r + 0 = 2 * r := by
  exact Nat.add_zero (2 * r)

theorem height_one_complement_step (r s : Nat) : 2 * (r + 1 + s) = 2 * (r + s) + 2 := by
  rw [Nat.add_right_comm r 1 s, Nat.mul_add, Nat.mul_one]

theorem quadric_dim_plus_two (r s : Nat) : (2 * r + s + 2) - 2 = 2 * r + s := by
  exact Nat.add_sub_cancel (2 * r + s) 2

theorem completion_add_nonsingular (r1 r2 s : Nat) :
    2 * (r1 + r2 + s) = 2 * r1 + 2 * (r2 + s) := by
  rw [Nat.add_assoc r1 r2 s, Nat.mul_add]

theorem char2_doubled_dim_zero_rad (r : Nat) : (2 * r + r) + r = 4 * r := by
  rw [Nat.add_assoc, ← Nat.two_mul r, ← Nat.two_mul (2 * r), ← Nat.mul_assoc]

theorem excellent_conn_dim_nine (r s : Nat) : r + s <= 9 -> 2 * r + s <= 18 := by
  intro h
  have h1 : 2 * r + s <= 2 * (r + s) := completion_dim_ge_form_dim r s
  have h2 : 2 * (r + s) <= 2 * 9 := Nat.mul_le_mul_left 2 h
  exact Nat.le_trans h1 h2

theorem pfister_dim_step (k : Nat) : 2 ^ (k + 1) = 2 * 2 ^ k := by
  rw [Nat.pow_succ, Nat.mul_comm]

theorem pfister_dim_pos (k : Nat) : 1 <= 2 ^ k := by
  exact Nat.one_le_pow k 2 (by decide)

theorem pfister_neighbour_gap (k m : Nat) : (2 ^ k + m) - m = 2 ^ k := by
  exact Nat.add_sub_cancel (2 ^ k) m

theorem vishik_binary_bound (a b : Nat) : a <= b -> a + b <= 2 * b := by
  intro h
  rw [Nat.two_mul]
  exact Nat.add_le_add_right h b

theorem mdt_segment_add (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem product_quadrics_sum (d1 d2 : Nat) : (d1 + 2) + (d2 + 2) = (d1 + d2) + 4 := by
  rw [Nat.add_assoc d1 2 (d2 + 2), Nat.add_left_comm 2 d2 2, ← Nat.add_assoc d1 d2 (2 + 2)]

theorem nonsing_excess_bound (r s : Nat) : r <= 2 * r + s := by
  have h1 : r <= 2 * r := by
    rw [Nat.two_mul]
    exact Nat.le_add_right r r
  exact Nat.le_trans h1 (Nat.le_add_right (2 * r) s)

end ScullyZhuChar2QuadricsMdt
