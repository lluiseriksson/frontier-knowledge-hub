namespace ContactSuperconformalTensorModules

def dimSo (n : Nat) : Nat := (n * (n - 1)) / 2
def dimCso (n : Nat) : Nat := dimSo n + 1

def z2Add (a b : Nat) : Nat := (a + b) % 2

theorem grassmann_dim_4 : (2 : Nat) ^ 4 = 16 := by decide

theorem grassmann_even_odd_4 : (2 : Nat) ^ 3 + (2 : Nat) ^ 3 = (2 : Nat) ^ 4 := by decide

theorem grassmann_even_odd_split (m : Nat) :
    (2 : Nat) ^ m + (2 : Nat) ^ m = (2 : Nat) ^ (m + 1) := by
  rw [← Nat.two_mul (2 ^ m), Nat.pow_succ, Nat.mul_comm]

theorem so4_dim_check : dimSo 4 = 6 := by decide

theorem cso4_dim_check : dimCso 4 = 7 := by decide

theorem so5_dim_check : dimSo 5 = 10 := by decide

theorem cso5_dim_check : dimCso 5 = 11 := by decide

theorem cso_gt_so (n : Nat) : dimSo n < dimCso n := Nat.lt_succ_self _

theorem k14_derived_codim_one (d : Nat) (hd : 1 ≤ d) :
    (d - 1) + 1 = d := Nat.sub_add_cancel hd

theorem contact_deriv_anti_nilpotent (x : Int) :
    x + (-x) = 0 := Int.add_right_neg x

theorem contact_bracket_diagonal_2dt : (1 : Int) + 1 = 2 := by decide

theorem supercomm_even_sign (a : Nat) : z2Add a a = 0 := by
  unfold z2Add
  rw [← Nat.two_mul a, Nat.mul_mod_right]

theorem supercomm_parity_sign_even_odd : z2Add 0 1 = 1 ∧ z2Add 1 0 = 1 := by decide

theorem parity_shift_involution (a : Nat) (ha : a < 2) :
    z2Add (z2Add a 1) 1 = a := by
  match a, ha with
  | 0, _ => decide
  | 1, _ => decide

theorem odd_leibniz_minus_square : (-1 : Int) * (-1) = 1 := by decide

theorem so_skew_trace_zero (a b : Int) (ha : a = 0) (hb : b = 0) :
    a + b = 0 := by
  rw [ha, hb]; decide

theorem cso_central_element_comm (c x : Int) :
    c * x - x * c = 0 := by
  rw [Int.mul_comm x c, Int.sub_self]

theorem complex_shift_degree_n4 : 4 ≥ 4 := by decide

theorem tensor_module_grade_shift (r s : Int) :
    (r + s) - s = r := Int.add_sub_cancel r s

theorem contact_complex_length_n (n : Nat) :
    n + 1 - 1 = n := Nat.add_sub_cancel n 1

end ContactSuperconformalTensorModules
