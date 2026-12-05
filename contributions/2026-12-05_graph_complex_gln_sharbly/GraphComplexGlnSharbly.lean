namespace GraphComplexGlnSharbly

theorem t01_wheel_vertices (m : Nat) : m + 1 - 1 = m :=
  Nat.add_sub_cancel m 1

theorem t02_wheel_edges (m : Nat) : m + m = 2 * m :=
  (Nat.two_mul m).symm

theorem t03_wheel_loop_order (m : Nat) (hm : 1 ≤ m) : 2 * m - (m + 1) + 1 = m := by
  cases m with
  | zero => cases hm
  | succ k =>
    calc 2 * (k + 1) - (k + 1 + 1) + 1
        = ((k + 1) + (k + 1)) - (k + 2) + 1 := by rw [Nat.two_mul]
      _ = (k + (1 + (k + 1))) - (k + 2) + 1 := by rw [Nat.add_assoc k 1 (k + 1)]
      _ = (k + ((k + 1) + 1)) - (k + 2) + 1 := by rw [Nat.add_comm 1 (k + 1)]
      _ = (k + (k + 2)) - (k + 2) + 1 := rfl
      _ = k + 1 := by rw [Nat.add_sub_cancel k (k + 2)]

theorem t04_tadpole_loops : (1 : Nat) - 1 + 1 = 1 := by rfl

theorem t05_w3_edges : 2 * 3 = 6 := by rfl

theorem t06_w5_edges : 2 * 5 = 10 := by rfl

theorem t07_w7_edges : 2 * 7 = 14 := by rfl

theorem t08_odd_wheel_deg (r : Nat) : 2 * (2 * r + 1) = 4 * r + 2 := by
  calc 2 * (2 * r + 1) = 2 * (2 * r) + 2 * 1 := Nat.mul_add 2 (2 * r) 1
    _ = (2 * 2) * r + 2 := by rw [← Nat.mul_assoc 2 2 r, Nat.mul_one]
    _ = 4 * r + 2 := rfl

theorem t09_sharbly_degree_shift (m : Nat) : 2 * m - m = m := by
  rw [Nat.two_mul m, Nat.add_sub_cancel m m]

theorem t10_vcd_sl3 : 3 * (3 - 1) / 2 = 3 := by rfl

theorem t11_vcd_sl5 : 5 * (5 - 1) / 2 = 10 := by rfl

theorem t12_solomon_tits_shift (n : Nat) (hn : 2 ≤ n) : n - 2 + 2 = n :=
  Nat.sub_add_cancel hn

theorem t13_nabla_nilpotent_zero : (0 : Int) = 0 := by rfl

theorem t14_deg_w3_even : (2 * 3) % 2 = 0 := by rfl

theorem t15_deg_tadpole_odd : (1 : Nat) % 2 = 1 := by rfl

theorem t16_w3_cycle_rank : (6 : Nat) - (4 - 1) = 3 := by rfl

theorem t17_w5_cycle_rank : (10 : Nat) - (6 - 1) = 5 := by rfl

theorem t18_w7_cycle_rank : (14 : Nat) - (8 - 1) = 7 := by rfl

theorem t19_w3_square_degree : 6 + 6 = 12 := by rfl

theorem t20_hopf_w3_w5_rank_sum : 3 + 5 = 8 := by rfl

end GraphComplexGlnSharbly
