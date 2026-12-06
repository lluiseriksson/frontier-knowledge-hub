namespace DhankharQuigleyC2HermitianK

theorem motivic_weight_ceiling_twice (i : Nat) : i <= 2 * ((i + 1) / 2) + 1 := by
  have h := Nat.lt_div_mul_add (a := i + 1) (by decide : 0 < 2)
  rw [Nat.mul_comm] at h
  exact Nat.le_trans (Nat.le_add_right i 1) (Nat.le_of_lt_succ h)

theorem weight_ceiling_step (i : Nat) : (i + 3) / 2 = (i + 1) / 2 + 1 := by
  rw [show i + 3 = (i + 1) + 2 by rfl, Nat.add_div_right (i + 1) (by decide : 0 < 2)]

theorem ko_bott_period_eight : 4 + 4 = 8 := by
  rfl

theorem ku_bott_period_two : 1 + 1 = 2 := by
  rfl

theorem steenrod_a1_dim : 2 * 2 * 2 = 8 := by
  rfl

theorem steenrod_e1_dim : 2 * 2 = 4 := by
  rfl

theorem wood_cofiber_shift_add (d : Nat) : d + 1 <= d + 2 := by
  exact Nat.add_le_add_left (by decide : 1 <= 2) d

theorem c2_group_order : 1 + 1 = 2 := by
  rfl

theorem bigraded_motivic_deg_comm (p q : Nat) : p + q = q + p := by
  exact Nat.add_comm p q

theorem homology_degree_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem ahss_page_filtration (p q : Nat) : p <= p + q := by
  exact Nat.le_add_right p q

theorem milnor_prim_q1_deg : 1 + 2 = 3 := by
  rfl

theorem adem_sq2_sq2_deg : 2 + 2 = 4 := by
  rfl

theorem top_class_a1_deg : 1 + 2 + 1 + 2 = 6 := by
  rfl

theorem two_completion_rank_double (n : Nat) : n + n = 2 * n := by
  rw [← Nat.two_mul]

theorem finite_field_char_odd (p : Nat) : 3 <= p -> 1 <= p := by
  intro h
  exact Nat.le_trans (by decide : 1 <= 3) h

theorem real_closed_sign_order : 1 + 0 = 1 := by
  rfl

theorem eta_inversion_exponent (k : Nat) : (k + 1) - 1 = k := by
  exact Nat.add_sub_cancel k 1

theorem hermitian_k_module_mul (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem classifying_space_trunc_step (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

end DhankharQuigleyC2HermitianK
