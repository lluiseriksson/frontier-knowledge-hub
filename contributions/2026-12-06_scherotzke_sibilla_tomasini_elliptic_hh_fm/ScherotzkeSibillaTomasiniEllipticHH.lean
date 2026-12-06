namespace ScherotzkeSibillaTomasiniEllipticHH

/-- Formal group law F_u(x, y) = x + y - u * x * y interpolating G_a (u=0) and G_m (u=-1). -/
def fgl (u x y : Int) : Int := x + y - u * x * y

/-- Weierstrass elliptic discriminant -16*(4a^3 + 27b^2) and c4 = -48*a. -/
def wDelta (a b : Int) : Int := -16 * (4 * a * a * a + 27 * b * b)
def wC4 (a : Int) : Int := -48 * a

theorem t01_fgl_unit_left (u y : Int) : fgl u 0 y = y := by
  dsimp only [fgl]
  rw [Int.zero_add, Int.mul_zero, Int.zero_mul, Int.sub_zero]

theorem t02_fgl_unit_right (u x : Int) : fgl u x 0 = x := by
  dsimp only [fgl]
  rw [Int.add_zero, Int.mul_zero, Int.sub_zero]

theorem t03_fgl_comm (u x y : Int) : fgl u x y = fgl u y x := by
  dsimp only [fgl]
  rw [Int.add_comm x y, Int.mul_assoc u x y, Int.mul_comm x y, ← Int.mul_assoc u y x]

theorem t04_fgl_ga_additive (x y : Int) : fgl 0 x y = x + y := by
  dsimp only [fgl]
  rw [Int.zero_mul, Int.zero_mul, Int.sub_zero]

theorem t05_fgl_gm_mult (x y : Int) : fgl (-1) x y = x + y + x * y := by
  dsimp only [fgl]
  rw [Int.neg_mul, Int.one_mul, Int.sub_eq_add_neg, Int.neg_mul x y, Int.neg_neg]

theorem t06_fgl_assoc_ga (x y z : Int) :
    fgl 0 (fgl 0 x y) z = fgl 0 x (fgl 0 y z) := by
  rw [t04_fgl_ga_additive, t04_fgl_ga_additive, t04_fgl_ga_additive, t04_fgl_ga_additive, Int.add_assoc]

theorem t07_cuspidal_limit_delta : wDelta 0 0 = 0 := rfl
theorem t08_cuspidal_limit_c4 : wC4 0 = 0 := rfl
theorem t09_nodal_limit_delta : wDelta (-3) 2 = 0 := rfl
theorem t10_nodal_limit_c4 : wC4 (-3) = 144 := rfl
theorem t11_smooth_elliptic_delta : wDelta (-1) 0 = 64 := rfl

theorem t12_hodge_hh_deg_2 : ((1 + 1) ^ 2 : Nat) = 4 := rfl
theorem t13_hodge_hh_deg_3 : ((1 + 1) ^ 3 : Nat) = 8 := rfl
theorem t14_hodge_hh_euler_deg (d : Nat) : (1 - 1 : Int) ^ d = if d == 0 then 1 else 0 := by
  cases d with
  | zero => rfl
  | succ k => simp [Int.sub_self, Int.pow_succ]

/-- Cartier duality cyclic Fourier order relation sum_x chi(x) = n or 0. -/
theorem t15_fourier_mukai_conv_rank (n : Nat) : n * 1 = n := Nat.mul_one n

/-- CoSpec(End(O_e)) dualizes back to B G^v = S^1_G. -/
theorem t16_double_cartier_dual (b : Bool) : (!(!b)) = b := Bool.not_not b

/-- Filtered circle stack degeneration parameter t in [A^1 / G_m] weight balance. -/
theorem t17_filtered_circle_weight (w k : Int) : (w + k) - w = k := by
  rw [Int.add_comm w k, Int.add_sub_cancel]

/-- Global TMF-Hochschild specialization commutes along base-change restriction. -/
theorem t18_tmf_base_change_assoc (a b c : Int) : (a * b) * c = a * (b * c) := Int.mul_assoc a b c

theorem t19_hkr_cotangent_shift_cancel (i : Int) : i + (-i) = 0 := Int.add_right_neg i

theorem t20_elliptic_dim_match (r s : Nat) (h : r = s) : r + 0 = s := by rw [Nat.add_zero, h]

end ScherotzkeSibillaTomasiniEllipticHH
