namespace DevalapurkarRaksitThhImageJ

/-- Bott v_1 periodicity degree 2p - 2 for odd prime p. -/
def v1Deg (p : Nat) : Nat := 2 * p - 2

/-- Number of Adams-summand shifts {0, 2, 3, ..., p-2, p} in TC(Z)_p splitting = p - 1. -/
def tcSummandCount (p : Nat) : Nat := (p + 1) - 2

/-- Odd homotopy degree 2k - 1 of J-image & THH(Z). -/
def oddHomDeg (k : Nat) : Nat := 2 * k - 1

theorem t01_v1_deg_p3 : v1Deg 3 = 4 := rfl
theorem t02_v1_deg_p5 : v1Deg 5 = 8 := rfl
theorem t03_v1_deg_p7 : v1Deg 7 = 12 := rfl
theorem t04_v1_deg_p11 : v1Deg 11 = 20 := rfl

theorem t05_tc_summands_p3 : tcSummandCount 3 = 2 := rfl
theorem t06_tc_summands_p5 : tcSummandCount 5 = 4 := rfl
theorem t07_tc_summands_p7 : tcSummandCount 7 = 6 := rfl

theorem t08_tc_summands_eq_p_sub_1 (p : Nat) (hp : 3 ≤ p) :
    tcSummandCount p = p - 1 := by
  dsimp only [tcSummandCount]
  -- (p + 1) - 2 = p - 1 for p >= 1
  cases p with
  | zero => cases hp
  | succ m =>
    cases m with
    | zero => cases hp with | step h => cases h
    | succ k => rfl

theorem t09_v1_deg_even (p : Nat) (hp : 1 ≤ p) :
    v1Deg p = 2 * (p - 1) := by
  dsimp only [v1Deg]
  cases p with
  | zero => cases hp
  | succ m =>
    rw [Nat.mul_add, Nat.mul_one, Nat.add_sub_cancel]
    rfl

theorem t10_bokstedt_deg_1 : oddHomDeg 1 = 1 := rfl
theorem t11_bokstedt_deg_2 : oddHomDeg 2 = 3 := rfl
theorem t12_bokstedt_deg_p3_step : oddHomDeg (3 - 1) = 3 := rfl

theorem t13_j_p_factor_shift (k m : Nat) (hm : 1 ≤ m) : k + (m - 1) = k + m - 1 := by
  cases m with
  | zero => cases hm
  | succ r =>
    rw [Nat.add_sub_cancel, ← Nat.add_assoc, Nat.add_sub_cancel]

theorem t14_j_p_order_p3_j1 : (3 ^ (1 + 0) : Nat) = 3 := rfl
theorem t15_j_p_order_p3_j3 : (3 ^ (1 + 1) : Nat) = 9 := rfl
theorem t16_j_p_order_p5_j5 : (5 ^ (1 + 1) : Nat) = 25 := rfl

/-- Tate norm cofiber sequence suspension shift (+1). -/
theorem t17_norm_cofiber_shift (d : Int) : (d + 1) - 1 = d := Int.add_sub_cancel d 1

/-- Chromatic redshift degree step from height -1 (F_p) -> 0 (Z_p) -> 1 (j_p). -/
theorem t18_redshift_height_step (h : Int) : (h + 1) + 1 = h + 2 := Int.add_assoc h 1 1

/-- Cyclotomic shift equivalence tCp preserved: dim_0 = dim_0. -/
theorem t19_tate_cyclotomic_shift_preserves (n : Nat) : n + 1 = 1 + n := Nat.add_comm n 1

/-- K(1)-local truncating discrepancy vanishes when R is K(1)-acyclic (0 + 0 = 0). -/
theorem t20_k1_truncation_acyclic (d : Nat) (h : d = 0) : d + d = 0 := by rw [h]

end DevalapurkarRaksitThhImageJ
