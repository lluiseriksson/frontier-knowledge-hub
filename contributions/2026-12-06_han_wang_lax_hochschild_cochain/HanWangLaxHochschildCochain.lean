namespace HanWangLaxHochschildCochain

theorem gerstenhaber_bracket_deg_add (p q : Nat) :
    1 <= p -> (p + q) - 1 = (p - 1) + q := by
  intro h
  exact Nat.sub_add_comm h

theorem double_bracket_deg_assoc (p q r : Nat) :
    1 <= p -> (p + q - 1) + r = (p - 1) + (q + r) := by
  intro hp
  rw [Nat.sub_add_comm hp, Nat.add_assoc]

theorem keller_upper_tri_size (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem center_counterexample_t2_dim : 1 < 2 := by
  decide

theorem matrix_dg_cat_dim_assoc (a x b : Nat) : (a + x) + b = a + (x + b) := by
  exact Nat.add_assoc a x b

theorem span_two_cell_step (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem b_infinity_arity_pos (k : Nat) : 1 <= k + 1 := by
  exact Nat.le_add_left 1 k

theorem shift_functor_double_deg (n : Nat) : n + n = 2 * n := by
  rw [<- Nat.two_mul]

theorem lax_unity_zero_shift (d : Nat) : d + 0 = d := by
  exact Nat.add_zero d

theorem cochain_cup_deg_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem morita_bimodule_bound (k m : Nat) : k <= k * (m + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left k (Nat.le_add_left 1 m)

theorem fully_faithful_dg_sub (x y : Nat) : x <= y -> x + (y - x) = y := by
  intro h
  exact Nat.add_sub_cancel' h

theorem raf_skeleton_length_ge (l m : Nat) : l <= m -> l <= m + l := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right m l)

theorem internal_hom_shift_monotone (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem radical_square_zero_dim : 0 + 1 = 1 := by
  rfl

theorem colax_cohomology_deg (d : Nat) : 0 <= d := by
  exact Nat.zero_le d

theorem jacobi_two_step_sub (k : Nat) : (k + 2) - 2 = k := by
  exact Nat.add_sub_cancel k 2

theorem homotopy_equiv_cospan (n : Nat) : 1 <= n -> (n - 1) + 1 = n := by
  intro h
  exact Nat.sub_add_cancel h

theorem bar_complex_weight_bound (w : Nat) : w <= w + 1 := by
  exact Nat.le_add_right w 1

theorem t_x_diagonal_trace_le (a b : Nat) : a <= b -> a + a <= b + a := by
  intro h
  exact Nat.add_le_add_right h a

end HanWangLaxHochschildCochain
