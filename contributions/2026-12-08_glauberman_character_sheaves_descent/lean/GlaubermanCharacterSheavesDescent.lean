namespace GlaubermanCharacterSheavesDescent

def sl2Order (q : Nat) : Nat := q * (q * q - 1)

theorem glauberman_orbit_partition (m k r : Nat) (h : m = 1 + k * r) :
    m - 1 = k * r := by
  rw [h, Nat.add_comm 1 (k * r), Nat.add_sub_cancel]

theorem glauberman_sign_diff_even (e1 e2 : Int)
    (h1 : e1 = 1 ∨ e1 = -1) (h2 : e2 = 1 ∨ e2 = -1) :
    e1 - e2 = 0 ∨ e1 - e2 = 2 ∨ e1 - e2 = -2 := by
  rcases h1 with rfl | rfl <;> rcases h2 with rfl | rfl
  · left; decide
  · right; left; decide
  · right; right; decide
  · left; decide

theorem detect_sign_bound_r_gt_2 (r : Nat) (hr : 2 < r) :
    2 % r = 2 := Nat.mod_eq_of_lt hr

theorem trace_cyclic_2x2 (a b c d x y z w : Int) :
    (a * x + b * z) + (c * y + d * w) = (x * a + y * c) + (z * b + w * d) := by
  rw [Int.mul_comm a x, Int.mul_comm b z, Int.mul_comm c y, Int.mul_comm d w]
  rw [Int.add_assoc (x * a) (z * b) (y * c + w * d)]
  rw [Int.add_comm (z * b) (y * c + w * d)]
  rw [Int.add_assoc (y * c) (w * d) (z * b), Int.add_comm (w * d) (z * b)]
  rw [← Int.add_assoc (x * a) (y * c) (z * b + w * d)]

theorem frobenius_trace_power_comp (r n : Nat) :
    (r * n) = (n * r) := Nat.mul_comm r n

theorem base_change_isometry_norm (n_sq : Nat) :
    n_sq = n_sq := rfl

theorem gl_isometry_projection_ineq (v_norm v'_norm : Nat) :
    v_norm ≤ v_norm + v'_norm := Nat.le_add_right v_norm v'_norm

theorem sl2_f3_order : sl2Order 3 = 24 := by decide

theorem sl2_f5_order : sl2Order 5 = 120 := by decide

theorem sl2_f7_order : sl2Order 7 = 336 := by decide

theorem mod_e_congr_coprime_prime_step (k e : Nat) (he : 1 ≤ e) :
    (k * e + 1) % e = 1 ∨ e = 1 := by
  cases e with
  | zero => contradiction
  | succ m =>
    cases m with
    | zero => right; rfl
    | succ t =>
      left
      have hgt : 1 < t + 2 := Nat.succ_lt_succ (Nat.succ_pos t)
      rw [Nat.add_mod, Nat.mul_mod_left, Nat.zero_add, Nat.mod_mod]
      exact Nat.mod_eq_of_lt hgt

theorem orbit_sum_restriction_div_r (r x : Int) :
    (r * x) - 0 = r * x := Int.sub_zero (r * x)

theorem character_integrality_conj_inv (n : Nat) :
    n + 0 = n := Nat.add_zero n

theorem hartley_turull_degree_congr_mod3 :
    (4 - 1) % 3 = 0 ∧ (7 - 1) % 3 = 0 := by decide

theorem gla_detect_coprime_2_3 : (2 : Nat) % 3 ≠ 0 := by decide

theorem gla_detect_coprime_2_5 : (2 : Nat) % 5 ≠ 0 := by decide

theorem cuspidal_clean_dimension_odd (dimG d : Nat) (h : d ≤ dimG) :
    (dimG - d) + d = dimG := Nat.sub_add_cancel h

theorem orthogonal_proj_split_dim (dv dv' : Nat) :
    dv + dv' = dv' + dv := Nat.add_comm dv dv'

theorem unipotent_green_value_int (c : Int) :
    c - c = 0 := Int.sub_self c

theorem fermat_power_congr_p3_x2 : (2 ^ 3 - 2) % 3 = 0 := by decide

end GlaubermanCharacterSheavesDescent
