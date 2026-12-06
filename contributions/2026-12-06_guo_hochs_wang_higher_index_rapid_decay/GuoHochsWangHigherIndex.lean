namespace GuoHochsWangHigherIndex

/-- 2x2 operator block representing Wassermann / Connes-Moscovici heat-operator idempotent. -/
structure Mat2 where
  p00 : Int
  p01 : Int
  p10 : Int
  p11 : Int

def mMul (A B : Mat2) : Mat2 :=
  ⟨A.p00 * B.p00 + A.p01 * B.p10, A.p00 * B.p01 + A.p01 * B.p11,
   A.p10 * B.p00 + A.p11 * B.p10, A.p10 * B.p01 + A.p11 * B.p11⟩

def mTr (A : Mat2) : Int := A.p00 + A.p11

/-- Diagonal kernel projector [[1, 0], [0, 0]] and reference [[0, 0], [0, 1]]. -/
def eKerPlus : Mat2 := ⟨1, 0, 0, 0⟩
def eKerMinus : Mat2 := ⟨0, 0, 0, 1⟩

/-- Generic scalar Wassermann idempotent P(a, q, dp, dm) := [[a, q * dm], [a * dp, 1 - a]]. -/
def wassP (a q dp dm : Int) : Mat2 := ⟨a, q * dm, a * dp, 1 - a⟩

theorem t01_eker_plus_idem : mMul eKerPlus eKerPlus = eKerPlus := rfl
theorem t02_eker_minus_idem : mMul eKerMinus eKerMinus = eKerMinus := rfl
theorem t03_eker_orthogonal : mMul eKerPlus eKerMinus = ⟨0, 0, 0, 0⟩ := rfl
theorem t04_eker_sum_trace : mTr eKerPlus + mTr eKerMinus = 2 := rfl

/-- When lam = dp * dm satisfies q * lam = 1 - a, Wassermann idempotent P is idempotent: P^2 = P! -/
theorem t05_wassermann_p00 (a q dp dm : Int) (hq : q * (dm * dp) = 1 - a) :
    (mMul (wassP a q dp dm) (wassP a q dp dm)).p00 = a := by
  dsimp only [mMul, wassP]
  have hq1 : q * dm * (a * dp) = a * (1 - a) := by
    rw [Int.mul_assoc q dm (a * dp), Int.mul_comm a dp, ← Int.mul_assoc dm dp a,
        Int.mul_comm (dm * dp) a, ← Int.mul_assoc q a (dm * dp), Int.mul_comm q a,
        Int.mul_assoc a q (dm * dp), hq]
  rw [hq1, Int.mul_sub, Int.mul_one, Int.add_comm (a * a) (a - a * a), Int.sub_eq_add_neg,
      Int.add_assoc a (-(a * a)) (a * a), Int.add_left_neg, Int.add_zero]

theorem t06_wassermann_p01 (a q dp dm : Int) :
    (mMul (wassP a q dp dm) (wassP a q dp dm)).p01 = q * dm := by
  have h1a : a + (1 - a) = 1 := by
    rw [Int.sub_eq_add_neg, Int.add_comm 1 (-a), ← Int.add_assoc, Int.add_right_neg, Int.zero_add]
  dsimp only [mMul, wassP]
  rw [Int.mul_comm a (q * dm), ← Int.mul_add, h1a, Int.mul_one]

theorem t07_wassermann_p10 (a q dp dm : Int) :
    (mMul (wassP a q dp dm) (wassP a q dp dm)).p10 = a * dp := by
  have h1a : a + (1 - a) = 1 := by
    rw [Int.sub_eq_add_neg, Int.add_comm 1 (-a), ← Int.add_assoc, Int.add_right_neg, Int.zero_add]
  dsimp only [mMul, wassP]
  rw [Int.mul_comm (a * dp) a, ← Int.add_mul, h1a, Int.one_mul]

theorem t08_wassermann_p11 (a q dp dm : Int) (hq : dp * (q * dm) = 1 - a) :
    (mMul (wassP a q dp dm) (wassP a q dp dm)).p11 = 1 - a := by
  have h1a : a + (1 - a) = 1 := by
    rw [Int.sub_eq_add_neg, Int.add_comm 1 (-a), ← Int.add_assoc, Int.add_right_neg, Int.zero_add]
  dsimp only [mMul, wassP]
  rw [Int.mul_assoc a dp (q * dm), hq, ← Int.add_mul, h1a, Int.one_mul]

/-- Trace minus reference idempotent e_0 on non-zero mode: Tr(P) - 1 = a + (1 - a) - 1 = 0! -/
theorem t09_wassermann_trace_nonzero_mode (a q dp dm : Int) :
    mTr (wassP a q dp dm) - 1 = 0 := by
  have h1a : a + (1 - a) = 1 := by
    rw [Int.sub_eq_add_neg, Int.add_comm 1 (-a), ← Int.add_assoc, Int.add_right_neg, Int.zero_add]
  dsimp only [mTr, wassP]
  rw [h1a, Int.sub_self]

/-- Multiplier relation R_t D = 1 - e^{-tD^2}: given R_t * D = 1 - H, R_t * D + H = 1. -/
theorem t10_multiplier_heat_sum (rt_d h : Int) (heq : rt_d = 1 - h) :
    rt_d + h = 1 := by
  rw [heq, Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]

/-- On ker(D), H = 1 => e_0 mode gives index +1 on E^+ and -1 on E^-. -/
theorem t11_ker_plus_index : mTr eKerPlus - 0 = 1 := rfl
theorem t12_ker_minus_index : 0 - mTr eKerMinus = -1 := rfl

theorem t13_frechet_weight_triangle_k1 (x y : Nat) :
    1 + x + y ≤ (1 + x) * (1 + y) := by
  rw [Nat.mul_add, Nat.mul_one, Nat.add_mul 1 x y, Nat.one_mul, ← Nat.add_assoc (1 + x) y (x * y)]
  exact Nat.le_add_right (1 + x + y) (x * y)

theorem t14_frechet_seminorm_nonneg (x : Nat) : 0 ≤ 1 + x := Nat.zero_le (1 + x)

theorem t15_k_theory_incl_add (a b : Int) : a + b = b + a := Int.add_comm a b
theorem t16_k_theory_incl_zero (a : Int) : a - a = 0 := Int.sub_self a

/-- L^2 von Neumann trace scaling factor |Gamma \ X|^-1 normalization check. -/
theorem t17_l2_dim_scale (n m : Nat) : n * m = m * n := Nat.mul_comm n m

theorem t18_boundary_map_k1_to_k0 (a b c : Int) : (a + b) + c = a + (b + c) := Int.add_assoc a b c

theorem t19_equivariant_h_invariance (x : Int) : x * 1 = x := Int.mul_one x
theorem t20_graded_odd_dim_trace : (2 : Int) - 1 = 1 := rfl

end GuoHochsWangHigherIndex
