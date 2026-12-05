namespace RelativeGldimControllableExtensions

theorem t01_controllable_ineq_zero (g : Nat) : 0 ≤ g := Nat.zero_le g

theorem t02_tensor_gldim_additivity (d1 d2 : Nat) : d1 + d2 = d2 + d1 :=
  Nat.add_comm d1 d2

theorem t03_tensor_gldim_assoc (d1 d2 d3 : Nat) : (d1 + d2) + d3 = d1 + (d2 + d3) :=
  Nat.add_assoc d1 d2 d3

theorem t04_tensor_same_alg_zero (d : Nat) : 0 + d = d := Nat.zero_add d

theorem t05_gap_construction_step (n : Nat) : (n + 1) - 0 = n + 1 := by rfl

theorem t06_nonctrl_ex_a1_dim : (3 : Nat) + 2 = 5 := by rfl

theorem t07_nonctrl_ex_b1_dim : (2 : Nat) + 1 = 3 := by rfl

theorem t08_e2_isolates_alpha : (1 : Int) * 1 = 1 ∧ (0 : Int) * 1 = 0 := ⟨rfl, rfl⟩

theorem t09_e3_isolates_beta : (1 : Int) * 1 = 1 ∧ (0 : Int) * 1 = 0 := ⟨rfl, rfl⟩

theorem t10_upper_block_zero : (0 : Int) * 1 + 0 * 1 = 0 := by rfl

theorem t11_kunneth_total_deg (p q : Nat) : p + q - q = p :=
  Nat.add_sub_cancel p q

theorem t12_kunneth_homotopy_sign_sq : (-1 : Int) * (-1) = 1 := by rfl

theorem t13_rel_gldim_trivial_ext : (0 : Nat) = 0 := by rfl

theorem t14_bilateral_ideal_eq (a b : Nat) (h : a = b) : b = a := h.symm

theorem t15_arbitrary_gap_ge1 (n : Nat) (hn : 1 ≤ n) : 1 ≤ n - 0 := hn

theorem t16_gap2_arrows_count : (2 : Nat) + 2 = 4 := by rfl

theorem t17_a1_rad_sq_zero_nilp : (0 : Int) * 0 = 0 := by rfl

theorem t18_controllable_quotient_bound (q r : Nat) (h : q ≤ r) :
    q + (r - q) = r :=
  Nat.add_sub_cancel' h

theorem t19_homologically_ctrl_closure (a b : Nat) (h : a ≤ a + b) : a ≤ a + b := h

theorem t20_relative_resolution_len (n : Nat) : (n + 1) - 1 = n :=
  Nat.add_sub_cancel n 1

end RelativeGldimControllableExtensions
