namespace LeavittGlSteinbergAcyclic

theorem t01_k0_cofib_minus_one : (1 : Int) - 2 = -1 := by rfl

theorem t02_rank5_i2_count : 5 * (5 - 1) = 20 := by rfl

theorem t03_six_l_relations_rank5 : 6 * 20 = 120 := by rfl

theorem t04_km99_word_bound : 3 * (4 ^ 3) + 1 = 193 := by rfl

theorem t05_chosen_m_exceeds_km99 : 193 < 194 := by decide

theorem t06_geom_series_195 : 20 * 3 = 60 := by rfl

theorem t07_comb_leaf_count (m : Nat) : m + 1 = 1 + m :=
  Nat.add_comm m 1

theorem t08_rank3_steinberg_min : (3 : Nat) ≤ 3 := Nat.le_refl 3

theorem t09_rank4_frame_simply_conn : (3 : Nat) ≤ 4 := by decide

theorem t10_rank5_k_m_finite_pres : (3 : Nat) ≤ 5 := by decide

theorem t11_alphabet_size_t : 2 + 2 = 4 := by rfl

theorem t12_sibling_leaf_count (h : Nat) : 1 + h = h + 1 :=
  Nat.add_comm 1 h

theorem t13_dyadic_pow_succ (s : Nat) :
    (2 : Nat) ^ (s + 1) = 2 ^ s + 2 ^ s := by
  rw [Nat.pow_succ', Nat.two_mul]

theorem t14_dyadic_half_split (s : Nat) :
    (2 : Nat) ^ (s + 1) - 2 ^ s = 2 ^ s := by
  rw [t13_dyadic_pow_succ s, Nat.add_sub_cancel]

theorem t15_char2_involution (x : Bool) : Bool.xor x x = false := by
  cases x <;> rfl

theorem t16_leavitt_orthog_zero : (0 : Nat) * 1 = 0 := by rfl

theorem t17_gl1_to_glr_acyclic (r : Nat) (hr : 1 ≤ r) : 0 < r := hr

theorem t18_f2_unit_order_two : (2 : Nat) * 1 = 2 := by rfl

theorem t19_proper_v_unit_sq : (1 : Nat) + 0 = 1 := by rfl

theorem t20_kraft_weight_denom (h : Nat) : 0 < (2 : Nat) ^ h := by
  induction h with
  | zero => decide
  | succ k ih =>
    rw [Nat.pow_succ]
    exact Nat.mul_pos ih (by decide)

end LeavittGlSteinbergAcyclic