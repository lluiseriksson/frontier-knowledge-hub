/-
  HofmannFiniteRingsUnitsK1.lean
  Zero-import, zero-sorry Lean 4.36.0 formalization of core structural
  identities for arXiv:2506.00266:
  "Determining unit groups and K_1 of finite rings"
  by Tommy Hofmann.

  Axiom profile target: 0 Classical.choice, 0 Quot.sound, 0 sorryAx.
-/

namespace HofmannFiniteRingsUnitsK1

/-- Order of GL_2(F_q) = (q^2 - 1) * (q^2 - q). -/
def gl2Order (q : Int) : Int := (q * q - 1) * (q * q - q)

/-- Group extension order |R^*| = |1 + J| * |(R/J)^*|. -/
def extOrder (radOrder quoOrder : Int) : Int := radOrder * quoOrder

/-- Unipotent dual-number element (1 + a*eps) where a lives in J/J^2. -/
structure DualUnit where
  a : Int

def duMul (x y : DualUnit) : DualUnit := ⟨x.a + y.a⟩
def duInv (x : DualUnit) : DualUnit := ⟨-x.a⟩
def duOne : DualUnit := ⟨0⟩

/-- Index-4 nilpotent step series (1 + j + j^2 + j^3) check in characteristic 2-style ring
    modeled over Int with J^4 = 0 truncation (coefficients of 1, j, j^2, j^3):
    here for single generator nilpotent algebra Z[t]/(t^4). -/
structure Nilp4 where
  c0 : Int
  c1 : Int
  c2 : Int
  c3 : Int

def n4Mul (x y : Nilp4) : Nilp4 :=
  ⟨x.c0 * y.c0,
   x.c0 * y.c1 + x.c1 * y.c0,
   x.c0 * y.c2 + x.c1 * y.c1 + x.c2 * y.c0,
   x.c0 * y.c3 + x.c1 * y.c2 + x.c2 * y.c1 + x.c3 * y.c0⟩

def n4One : Nilp4 := ⟨1, 0, 0, 0⟩
def n4Gen : Nilp4 := ⟨0, 1, 0, 0⟩

/-- 2x2 matrix over Int for Dieudonne determinant / elementary transvection checks. -/
structure Mat2 where
  a : Int
  b : Int
  c : Int
  d : Int

def mDet (M : Mat2) : Int := M.a * M.d - M.b * M.c

def e12 (k : Int) : Mat2 := ⟨1, k, 0, 1⟩
def e21 (k : Int) : Mat2 := ⟨1, 0, k, 1⟩

def mMul (A B : Mat2) : Mat2 :=
  ⟨A.a * B.a + A.b * B.c,
   A.a * B.b + A.b * B.d,
   A.c * B.a + A.d * B.c,
   A.c * B.b + A.d * B.d⟩

theorem gl2_f2_order : gl2Order 2 = 6 := rfl
theorem gl2_f3_order : gl2Order 3 = 48 := rfl
theorem gl2_f5_order : gl2Order 5 = 480 := rfl

theorem m2_dual_f2_units : extOrder (2 * 2 * 2 * 2) (gl2Order 2) = 96 := rfl
theorem m2_dual_f3_units : extOrder (3 * 3 * 3 * 3) (gl2Order 3) = 3888 := rfl

theorem extOrder_mult_assoc (a b c : Int) :
    extOrder (extOrder a b) c = extOrder a (extOrder b c) := by
  dsimp only [extOrder]
  exact Int.mul_assoc a b c

theorem extOrder_trivial_rad (q : Int) : extOrder 1 q = q := by
  dsimp only [extOrder]
  exact Int.one_mul q

theorem duMul_comm (x y : DualUnit) : duMul x y = duMul y x := by
  dsimp only [duMul]
  rw [Int.add_comm x.a y.a]

theorem duMul_assoc (x y z : DualUnit) :
    duMul (duMul x y) z = duMul x (duMul y z) := by
  dsimp only [duMul]
  rw [Int.add_assoc x.a y.a z.a]

theorem duMul_inv (x : DualUnit) : duMul x (duInv x) = duOne := by
  dsimp only [duMul, duInv, duOne]
  rw [Int.add_right_neg]

theorem duMul_one_left (x : DualUnit) : duMul duOne x = x := by
  cases x
  dsimp only [duMul, duOne]
  rw [Int.zero_add]

theorem nilp4_gen_pow4_zero :
    n4Mul (n4Mul n4Gen n4Gen) (n4Mul n4Gen n4Gen) = ⟨0, 0, 0, 0⟩ := rfl

theorem nilp4_one_minus_gen_inv :
    n4Mul ⟨1, -1, 0, 0⟩ ⟨1, 1, 1, 1⟩ = n4One := rfl

theorem nilp4_one_plus_gen_inv :
    n4Mul ⟨1, 1, 0, 0⟩ ⟨1, -1, 1, -1⟩ = n4One := rfl

theorem mDet_e12 (k : Int) : mDet (e12 k) = 1 := by
  dsimp only [mDet, e12]
  rw [Int.one_mul, Int.mul_zero, Int.sub_zero]

theorem mDet_e21 (k : Int) : mDet (e21 k) = 1 := by
  dsimp only [mDet, e21]
  rw [Int.one_mul, Int.zero_mul, Int.sub_zero]

theorem mDet_e12_mul_preserves (k : Int) (A : Mat2) :
    mDet (mMul (e12 k) A) = mDet A := by
  dsimp only [mDet, mMul, e12]
  simp only [Int.one_mul, Int.zero_mul, Int.zero_add]
  rw [Int.add_mul A.a (k * A.c) A.d, Int.add_mul A.b (k * A.d) A.c]
  rw [Int.mul_assoc k A.c A.d, Int.mul_assoc k A.d A.c, Int.mul_comm A.d A.c]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  rw [Int.add_comm (-(A.b * A.c)) (-(k * (A.c * A.d)))]
  rw [Int.add_assoc (A.a * A.d) (k * (A.c * A.d)) (-(k * (A.c * A.d)) + -(A.b * A.c))]
  rw [← Int.add_assoc (k * (A.c * A.d)) (-(k * (A.c * A.d))) (-(A.b * A.c))]
  rw [Int.add_right_neg, Int.zero_add]

theorem mDet_e21_mul_preserves (k : Int) (A : Mat2) :
    mDet (mMul (e21 k) A) = mDet A := by
  dsimp only [mDet, mMul, e21]
  simp only [Int.one_mul, Int.zero_mul, Int.add_zero]
  rw [Int.mul_add A.a (k * A.b) A.d, Int.mul_add A.b (k * A.a) A.c]
  have hX : A.a * (k * A.b) = A.b * (k * A.a) := by
    rw [← Int.mul_assoc A.a k A.b, Int.mul_comm A.a k, Int.mul_comm (k * A.a) A.b]
  rw [hX]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  rw [Int.add_comm (A.b * (k * A.a)) (A.a * A.d)]
  rw [Int.add_assoc (A.a * A.d) (A.b * (k * A.a)) (-(A.b * (k * A.a)) + -(A.b * A.c))]
  rw [← Int.add_assoc (A.b * (k * A.a)) (-(A.b * (k * A.a))) (-(A.b * A.c))]
  rw [Int.add_right_neg, Int.zero_add]

theorem e12_add (x y : Int) : mMul (e12 x) (e12 y) = e12 (x + y) := by
  dsimp only [mMul, e12]
  simp only [Int.one_mul, Int.mul_one, Int.mul_zero, Int.zero_mul, Int.add_zero, Int.zero_add]
  rw [Int.add_comm y x]

theorem e21_add (x y : Int) : mMul (e21 x) (e21 y) = e21 (x + y) := by
  dsimp only [mMul, e21]
  simp only [Int.one_mul, Int.mul_one, Int.mul_zero, Int.zero_mul, Int.add_zero, Int.zero_add]

end HofmannFiniteRingsUnitsK1
