namespace TateHochschildGorensteinFm

theorem t01_tate_shift_dim0 : -(2 : Int) * 0 + 1 = 1 := by rfl

theorem t02_tate_shift_dim1 : -(2 : Int) * 1 + 1 = -1 := by rfl

theorem t03_tate_shift_dim2 : -(2 : Int) * 2 + 1 = -3 := by rfl

theorem t04_tate_shift_dim3 : -(2 : Int) * 3 + 1 = -5 := by rfl

theorem t05_shift_gap (d : Int) : (-(2 * d) + 1) - (-(2 * d)) = 1 := by
  rw [Int.sub_eq_add_neg, Int.neg_neg, Int.add_comm (-(2 * d)) 1,
      Int.add_assoc 1 (-(2 * d)) (2 * d), Int.add_comm (-(2 * d)) (2 * d),
      ← Int.sub_eq_add_neg, Int.sub_self, Int.add_zero]

theorem t06_tree_degree_sum_n2 : 1 + 1 = 2 * (2 - 1) := by rfl

theorem t07_tree_claw_excess : (3 : Int) - 2 = 3 - 2 := by rfl

theorem t08_tree_htree_sum : (3 : Nat) + 3 + 1 + 1 + 1 + 1 = 2 * 5 := by rfl

theorem t09_surface_chi_g1_b1 : (2 : Int) - 2 * 1 - 1 = -1 := by rfl

theorem t10_surface_open_b1 (g b : Nat) (hb : 1 ≤ b) :
    (1 : Int) - ((2 * g + b - 1 : Nat) : Int) = 2 - 2 * (g : Int) - (b : Int) := by
  have hle : 1 ≤ 2 * g + b := Nat.le_trans hb (Nat.le_add_left b (2 * g))
  have hnat : 2 * g + b - 1 + 1 = 2 * g + b := Nat.sub_add_cancel hle
  have hint : ((2 * g + b - 1 : Nat) : Int) + 1 = 2 * (g : Int) + (b : Int) := by
    have h1 := congrArg (fun x : Nat => (x : Int)) hnat
    rw [Int.natCast_add, Int.natCast_add, Int.natCast_mul] at h1
    exact h1
  have hsub (k : Int) : (1 : Int) - k = (2 : Int) - (k + 1) := by
    have h21 : (1 : Int) + (-1) = 0 := rfl
    calc (1 : Int) - k
        = (1 + 0) + (-k) := by rw [Int.sub_eq_add_neg, Int.add_zero]
      _ = (1 + (1 + (-1))) + (-k) := by rw [← h21]
      _ = ((1 + 1) + (-1)) + (-k) := by rw [← Int.add_assoc (1 : Int) 1 (-1)]
      _ = (1 + 1) + ((-1) + (-k)) := Int.add_assoc (1 + 1 : Int) (-1) (-k)
      _ = (2 : Int) + (-(1 + k)) := by rw [← Int.neg_add]; rfl
      _ = (2 : Int) - (k + 1) := by rw [Int.add_comm 1 k, ← Int.sub_eq_add_neg]
  calc (1 : Int) - ((2 * g + b - 1 : Nat) : Int)
      = (2 : Int) - (((2 * g + b - 1 : Nat) : Int) + 1) := hsub _
    _ = (2 : Int) - (2 * (g : Int) + (b : Int)) := by rw [hint]
    _ = 2 - 2 * (g : Int) - (b : Int) := by
        rw [Int.sub_eq_add_neg, Int.neg_add, ← Int.add_assoc, ← Int.sub_eq_add_neg, ← Int.sub_eq_add_neg]

theorem t11_sphere3_euler_char : (1 : Int) + (-1) ^ 3 = 0 := by rfl

theorem t12_dualizing_square_dim (d : Int) : -(2 * d) = (-d) + (-d) := by
  calc -(2 * d) = -(d + d) := by rw [Int.two_mul d]
    _ = (-d) + (-d) := Int.neg_add

theorem t13_star_tree_leaves : (3 : Nat) - 2 + 1 = 2 := by rfl

theorem t14_rd_end_chi_odd (k : Nat) : (1 : Int) - (-1 : Int) ^ (2 * k + 1) = 2 := by
  have hp : (-1 : Int) ^ (2 * k + 1) = -1 := by
    rw [Int.pow_succ, Int.pow_mul]
    have hsq : (-1 : Int) ^ 2 = 1 := rfl
    rw [hsq, Int.one_pow, Int.one_mul]
  rw [hp]
  rfl

theorem t15_rd_end_chi_even (k : Nat) : (1 : Int) - (-1 : Int) ^ (2 * k) = 0 := by
  rw [Int.pow_mul]
  have hsq : (-1 : Int) ^ 2 = 1 := rfl
  rw [hsq, Int.one_pow]
  rfl

theorem t16_compact_exhaustion_step (n : Nat) : n ≤ n + 1 :=
  Nat.le_succ n

theorem t17_diagonal_shift_parity (d : Int) : (-(2 * d)) - 2 * (-d) = 0 := by
  rw [← Int.mul_neg 2 d, Int.sub_self]

theorem t18_surface_g2_3ends_chi : (2 : Int) - 2 * 2 - 3 = -5 := by rfl

theorem t19_surface_g2_3ends_b1 : 2 * 2 + 3 - 1 = 6 := by rfl

theorem t20_recon_dims_le3 : (1 : Nat) ≤ 3 ∧ 2 ≤ 3 ∧ 3 ≤ 3 := by
  exact ⟨by decide, by decide, by decide⟩

end TateHochschildGorensteinFm
