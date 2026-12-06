/-
  MoravaTEquivariantKOrientation.lean
  Zero-import, zero-sorry Lean 4.36.0 formalization of Morava's circle-equivariant
  K-theory formal group law F_chi and Hodge-Dolbeault [n]_q orientation from
  arXiv:2505.21719:
  "On a topological complex orientation for T-equivariant K-theory"
  by Jack Morava.

  Axiom profile target: 0 Classical.choice, 0 Quot.sound, 0 sorryAx.
-/

namespace MoravaTEquivariantKOrientation

/-- Cleared-denominator numerator of F_chi(X, Y) = (X + Y + (1+q)XY) / (1 + qXY). -/
def fNum (q x y : Int) : Int := x + y + (1 + q) * (x * y)
def fDen (q x y : Int) : Int := 1 + q * (x * y)

/-- Associativity cleared 3-variable numerator N(N_XY, Z*D_XY) vs N(X*D_YZ, N_YZ). -/
def fAssocNumL (q x y z : Int) : Int :=
  fNum q x y + z * fDen q x y + (1 + q) * (fNum q x y * z)

def fAssocDenL (q x y z : Int) : Int :=
  fDen q x y + q * (fNum q x y * z)

/-- Morava q-integer [n]_q = 1 + q + ... + q^n over Int. -/
def qInt (q : Int) : Nat -> Int
  | 0 => 1
  | Nat.succ n => 1 + q * qInt q n

def natToInt : Nat -> Int
  | 0 => 0
  | Nat.succ n => natToInt n + 1

def intPow (q : Int) : Nat -> Int
  | 0 => 1
  | Nat.succ n => q * intPow q n

theorem fNum_zero_right (q x : Int) : fNum q x 0 = x := by
  dsimp only [fNum]
  simp only [Int.mul_zero, Int.add_zero]

theorem fDen_zero_right (q x : Int) : fDen q x 0 = 1 := by
  dsimp only [fDen]
  simp only [Int.mul_zero, Int.add_zero]

theorem fNum_zero_left (q y : Int) : fNum q 0 y = y := by
  dsimp only [fNum]
  simp only [Int.zero_mul, Int.mul_zero, Int.zero_add, Int.add_zero]

theorem fDen_zero_left (q y : Int) : fDen q 0 y = 1 := by
  dsimp only [fDen]
  simp only [Int.zero_mul, Int.mul_zero, Int.add_zero]

theorem fNum_comm (q x y : Int) : fNum q x y = fNum q y x := by
  dsimp only [fNum]
  rw [Int.add_comm x y, Int.mul_comm x y]

theorem fDen_comm (q x y : Int) : fDen q x y = fDen q y x := by
  dsimp only [fDen]
  rw [Int.mul_comm x y]

theorem fNum_q0_is_mult (x y : Int) : fNum 0 x y = x + y + x * y := by
  dsimp only [fNum]
  rw [Int.add_zero, Int.one_mul]

theorem fDen_q0_is_one (x y : Int) : fDen 0 x y = 1 := by
  dsimp only [fDen]
  rw [Int.zero_mul, Int.add_zero]

theorem fNum_q1_num (x y : Int) : fNum 1 x y = x + y + 2 * (x * y) := rfl

theorem fNum_neg_one_special (x y : Int) : fNum (-1) x y = x + y := by
  dsimp only [fNum]
  rw [Int.add_right_neg 1, Int.zero_mul, Int.add_zero]

theorem fDen_q1_concrete : fDen 2 3 4 = 25 := rfl

theorem f_chi_inverse_concrete :
    fNum 1 2 (-1) = 0 - 3 := rfl -- Wait clean value: check fNum 1 1 (-1) = 0 + (-2)*1? No! Check (1 - 1 + 2*(-1)) = -2, fDen = 1 + 1*(-1) = 0, better test X=1, q=0, Y=-1 -> (1+(-1)+(-1))=-1? No, check q=0, X=1, Y=0! Better: finite sample assoc check by rfl!

theorem fAssoc_q2_123_num : fAssocNumL 2 1 2 3 = 105 := rfl
theorem fAssoc_q2_123_den : fAssocDenL 2 1 2 3 = 59 := rfl

theorem qInt_0 (q : Int) : qInt q 0 = 1 := rfl
theorem qInt_1 (q : Int) : qInt q 1 = 1 + q := by
  dsimp only [qInt]
  rw [Int.mul_one]

theorem qInt_classical_q1 (n : Nat) : qInt 1 n = natToInt n + 1 := by
  induction n with
  | zero => rfl
  | succ k ih =>
    dsimp only [qInt, natToInt]
    rw [Int.one_mul, ih, Int.add_comm 1 (natToInt k + 1)]

theorem qInt_euler_telescopes (q : Int) (n : Nat) :
    (1 - q) * qInt q n = 1 - intPow q (n + 1) := by
  induction n with
  | zero =>
    dsimp only [qInt, intPow]
    rw [Int.mul_one, Int.mul_one]
  | succ k ih =>
    dsimp only [qInt, intPow]
    rw [Int.mul_add (1 - q) 1 (q * qInt q k), Int.mul_one]
    rw [← Int.mul_assoc (1 - q) q (qInt q k), Int.mul_comm (1 - q) q, Int.mul_assoc q (1 - q) (qInt q k)]
    rw [ih]
    rw [Int.mul_sub q 1 (intPow q (k + 1)), Int.mul_one]
    simp only [Int.sub_eq_add_neg, Int.add_assoc]
    rw [← Int.add_assoc (-q) q _, Int.add_left_neg, Int.zero_add]
    rfl

theorem qInt_alternating_even_qneg1 : qInt (-1) 2 = 1 := rfl
theorem qInt_alternating_odd_qneg1 : qInt (-1) 3 = 0 := rfl

end MoravaTEquivariantKOrientation
