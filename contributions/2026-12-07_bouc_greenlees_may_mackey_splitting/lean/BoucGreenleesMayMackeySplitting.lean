/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2405.18885
  (Bouc, Dell'Ambrogio, Martos: A general Greenlees-May splitting principle).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound, zero propext.
-/

namespace BoucGreenleesMayMackeySplitting

/-- Burnside ring B(C_2) element (a * [C_2/1] + b * [C_2/C_2]). -/
structure BC2 where
  a : Int
  b : Int
  deriving DecidableEq

def bc2One : BC2 := ⟨0, 1⟩
def bc2X : BC2 := ⟨1, 0⟩
def bc2Add (x y : BC2) : BC2 := ⟨x.a + y.a, x.b + y.b⟩
def bc2Mul (x y : BC2) : BC2 :=
  ⟨2 * x.a * y.a + x.a * y.b + x.b * y.a, x.b * y.b⟩

/-- Cleared-denominator 2 * e_1 = 2 - [C_2/1] and 2 * e_{C_2} = [C_2/1] wait: marks of [C_2/1] are (2,0), [C_2/C_2] are (1,1).
    Thus 2 e_1 = [C_2/1], 2 e_{C_2} = 2*[C_2/C_2] - [C_2/1]! -/
def bc2Idemp1x2 : BC2 := ⟨1, 0⟩
def bc2IdempC2x2 : BC2 := ⟨-1, 2⟩

/-- Mark homomorphism on B(C_2): (phi_1, phi_{C_2}) = (2a + b, b). -/
def bc2Ghost (x : BC2) : Int × Int := (2 * x.a + x.b, x.b)

/-- Brauer quotient projection at C_2 kills transfer im(tr_1^{C_2}) = Z*[C_2/1]. -/
def bc2BrauerC2 (x : BC2) : Int := x.b

/-- Burnside ring B(C_4) element (a*[C_4/1] + b*[C_4/C_2] + c*[C_4/C_4]). -/
structure BC4 where
  a : Int
  b : Int
  c : Int
  deriving DecidableEq

/-- Ghost marks of B(C_4): phi_1 = 4a + 2b + c, phi_2 = 2b + c, phi_4 = c.
    Multiplication via cleared denominator idempotents:
    [C_4/1]*[C_4/1] = 4[C_4/1], [C_4/1]*[C_4/2] = 2[C_4/1], [C_4/2]*[C_4/2] = 2[C_4/2]. -/
def bc4Mul (x y : BC4) : BC4 :=
  ⟨4 * x.a * y.a + 2 * x.a * y.b + 2 * x.b * y.a + x.a * y.c + x.c * y.a,
   2 * x.b * y.b + x.b * y.c + x.c * y.b,
   x.c * y.c⟩

def bc4Add (x y : BC4) : BC4 := ⟨x.a + y.a, x.b + y.b, x.c + y.c⟩
def bc4One : BC4 := ⟨0, 0, 1⟩
def bc4E1x4 : BC4 := ⟨1, 0, 0⟩       -- 4 * e_1 = [C_4/1]
def bc4E2x4 : BC4 := ⟨-1, 2, 0⟩      -- 4 * e_2 = 2[C_4/C_2] - [C_4/1]
def bc4E4x4 : BC4 := ⟨0, -2, 4⟩      -- 4 * e_4 = 4[C_4/C_4] - 2[C_4/C_2]

-- 1
theorem bc2_x_square_two_x : bc2Mul bc2X bc2X = ⟨2, 0⟩ := by rfl

-- 2
theorem bc2_one_left_id (x : BC2) : bc2Mul bc2One x = x := by
  cases x with | mk xa xb =>
  dsimp only [bc2Mul, bc2One]
  repeat rw [Int.mul_zero]
  repeat rw [Int.zero_mul]
  repeat rw [Int.one_mul]
  repeat rw [Int.zero_add]

-- 3
theorem bc2_mul_comm (x y : BC2) : bc2Mul x y = bc2Mul y x := by
  cases x with | mk xa xb =>
  cases y with | mk ya yb =>
  dsimp only [bc2Mul]
  rw [Int.mul_assoc 2 xa ya, Int.mul_comm xa ya, ← Int.mul_assoc 2 ya xa,
      Int.mul_comm xa yb, Int.mul_comm xb ya,
      Int.add_assoc (2 * ya * xa) (yb * xa) (ya * xb),
      Int.add_comm (yb * xa) (ya * xb),
      ← Int.add_assoc (2 * ya * xa) (ya * xb) (yb * xa),
      Int.mul_comm xb yb]

-- 4
theorem bc2_idemp_partition_x2 :
    bc2Add bc2Idemp1x2 bc2IdempC2x2 = ⟨0, 2⟩ := by rfl

-- 5
theorem bc2_idemp1_scaled_square :
    bc2Mul bc2Idemp1x2 bc2Idemp1x2 = ⟨2, 0⟩ := by rfl

-- 6
theorem bc2_idemp2_scaled_square :
    bc2Mul bc2IdempC2x2 bc2IdempC2x2 = ⟨-2, 4⟩ := by rfl

-- 7
theorem bc2_idemp_orthogonal :
    bc2Mul bc2Idemp1x2 bc2IdempC2x2 = ⟨0, 0⟩ := by rfl

-- 8
theorem bc2_brauer_kills_transfer (a : Int) :
    bc2BrauerC2 ⟨a, 0⟩ = 0 := by rfl

-- 9
theorem bc2_brauer_respects_mul (x y : BC2) :
    bc2BrauerC2 (bc2Mul x y) = bc2BrauerC2 x * bc2BrauerC2 y := by rfl

-- 10
theorem bc2_ghost_preserves_idemp1 :
    bc2Ghost bc2Idemp1x2 = (2, 0) := by rfl

-- 11
theorem bc2_ghost_preserves_idempC2 :
    bc2Ghost bc2IdempC2x2 = (0, 2) := by rfl

-- 12
theorem bc4_idemp_partition_x4 :
    bc4Add (bc4Add bc4E1x4 bc4E2x4) bc4E4x4 = ⟨0, 0, 4⟩ := by rfl

-- 13
theorem bc4_idemp1_scaled_square :
    bc4Mul bc4E1x4 bc4E1x4 = ⟨4, 0, 0⟩ := by rfl

-- 14
theorem bc4_idemp2_scaled_square :
    bc4Mul bc4E2x4 bc4E2x4 = ⟨-4, 8, 0⟩ := by rfl

-- 15
theorem bc4_idemp4_scaled_square :
    bc4Mul bc4E4x4 bc4E4x4 = ⟨0, -8, 16⟩ := by rfl

-- 16
theorem bc4_idemp_1_2_orthogonal :
    bc4Mul bc4E1x4 bc4E2x4 = ⟨0, 0, 0⟩ := by rfl

-- 17
theorem bc4_idemp_1_4_orthogonal :
    bc4Mul bc4E1x4 bc4E4x4 = ⟨0, 0, 0⟩ := by rfl

-- 18
theorem bc4_idemp_2_4_orthogonal :
    bc4Mul bc4E2x4 bc4E4x4 = ⟨0, 0, 0⟩ := by rfl

-- 19
theorem bc4_unit_x4_idempotent :
    bc4Mul bc4One bc4One = bc4One := by rfl

-- 20
theorem bc2_ghost_mult_unit_test :
    let x : BC2 := ⟨3, -5⟩
    let y : BC2 := ⟨-2, 7⟩
    bc2Ghost (bc2Mul x y) = ((bc2Ghost x).1 * (bc2Ghost y).1, (bc2Ghost x).2 * (bc2Ghost y).2) := by rfl

end BoucGreenleesMayMackeySplitting
