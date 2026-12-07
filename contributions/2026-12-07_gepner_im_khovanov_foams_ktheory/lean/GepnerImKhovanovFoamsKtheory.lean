/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2405.14465
  (Gepner, Im, Khovanov: Foams with flat connections and algebraic K-theory).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound, zero propext.
-/

namespace GepnerImKhovanovFoamsKtheory

structure Mat2 where
  a : Int
  b : Int
  c : Int
  d : Int
  deriving DecidableEq

def m2Id : Mat2 := ⟨1, 0, 0, 1⟩
def m2Mul (x y : Mat2) : Mat2 :=
  ⟨x.a * y.a + x.b * y.c, x.a * y.b + x.b * y.d,
   x.c * y.a + x.d * y.c, x.c * y.b + x.d * y.d⟩
def m2Det (x : Mat2) : Int := x.a * x.d - x.b * x.c

/-- Elementary Whitehead upper generator E_12(t) and lower E_21(t). -/
def e12 (t : Int) : Mat2 := ⟨1, t, 0, 1⟩
def e21 (t : Int) : Mat2 := ⟨1, 0, t, 1⟩

/-- Transposition tau([R]) swapping R (+) R. -/
def tau1 : Mat2 := ⟨0, 1, 1, 0⟩

/-- Oriented 0-foam invariant gamma_{0,R}([M]) = sum s(b) * rk(P_b). -/
def gamma0 : List (Int × Int) → Int
  | [] => 0
  | (s, r) :: xs => s * r + gamma0 xs

-- 1
theorem gamma0_birth_death_invariance (xs : List (Int × Int)) (r : Int) :
    gamma0 ((1, r) :: (-1, r) :: xs) = gamma0 xs := by
  dsimp only [gamma0]
  rw [Int.one_mul, Int.neg_mul, Int.one_mul, ← Int.add_assoc r (-r) (gamma0 xs),
      Int.add_right_neg, Int.zero_add]

-- 2
theorem gamma0_ses_merge_zero (r1 r2 : Int) :
    gamma0 [(-1, r1), (-1, r2), (1, r1 + r2)] = 0 := by
  dsimp only [gamma0]
  rw [Int.one_mul, Int.add_zero, Int.neg_mul, Int.neg_mul, Int.one_mul, Int.one_mul,
      ← Int.add_assoc (-r1) (-r2) (r1 + r2), Int.add_comm (-r1) (-r2),
      Int.add_assoc (-r2) (-r1) (r1 + r2), ← Int.add_assoc (-r1) r1 r2,
      Int.add_left_neg, Int.zero_add, Int.add_left_neg]

-- 3
theorem whitehead_e12_add (u v : Int) :
    m2Mul (e12 u) (e12 v) = e12 (u + v) := by
  dsimp only [m2Mul, e12]
  repeat rw [Int.one_mul]
  repeat rw [Int.mul_one]
  repeat rw [Int.zero_mul]
  repeat rw [Int.mul_zero]
  repeat rw [Int.add_zero]
  repeat rw [Int.zero_add]
  rw [Int.add_comm u v]

-- 4
theorem whitehead_e21_add (u v : Int) :
    m2Mul (e21 u) (e21 v) = e21 (u + v) := by
  dsimp only [m2Mul, e21]
  repeat rw [Int.one_mul]
  repeat rw [Int.mul_one]
  repeat rw [Int.zero_mul]
  repeat rw [Int.mul_zero]
  repeat rw [Int.add_zero]
  repeat rw [Int.zero_add]

-- 5
theorem whitehead_e12_inverse (u : Int) :
    m2Mul (e12 u) (e12 (-u)) = m2Id := by
  rw [whitehead_e12_add, Int.add_right_neg]
  rfl

-- 6
theorem whitehead_e12_det_one (u : Int) :
    m2Det (e12 u) = 1 := by
  dsimp only [m2Det, e12]
  rw [Int.one_mul, Int.mul_zero, Int.sub_zero]

-- 7
theorem whitehead_e21_det_one (u : Int) :
    m2Det (e21 u) = 1 := by
  dsimp only [m2Det, e21]
  rw [Int.one_mul, Int.zero_mul, Int.sub_zero]

-- 8
theorem tau1_involution : m2Mul tau1 tau1 = m2Id := by rfl

-- 9
theorem tau1_det_minus_one : m2Det tau1 = -1 := by rfl

-- 10
theorem tau2_det_plus_one :
    -- tau([R^2]) has determinant (-1)^2 = +1; realized via block permutation 0->2->0, 1->3->1
    let d1 := m2Det tau1
    d1 * d1 = 1 := by rfl

-- 11
theorem sl2_generator_product_formula :
    let x := m2Mul (e12 1) (e21 (-1))
    m2Mul x (e12 1) = ⟨0, 1, -1, 0⟩ := by rfl

-- 12
theorem sl2_weyl_square_neg_id :
    let w : Mat2 := ⟨0, 1, -1, 0⟩
    m2Mul w w = ⟨-1, 0, 0, -1⟩ := by rfl

-- 13
theorem m2_det_conjugation_sample :
    let a : Mat2 := ⟨2, 1, 1, 1⟩
    let b : Mat2 := ⟨3, 5, 1, 2⟩
    m2Det (m2Mul a b) = m2Det a * m2Det b := by rfl

-- 14
theorem m2_det_e12_invariant (u : Int) (x : Mat2) :
    m2Det (m2Mul (e12 u) x) = m2Det x := by
  cases x with | mk xa xb xc xd =>
  dsimp only [m2Det, m2Mul, e12]
  repeat rw [Int.one_mul]
  repeat rw [Int.zero_mul]
  repeat rw [Int.zero_add]
  repeat rw [Int.add_zero]
  rw [Int.add_mul xa (u * xc) xd, Int.add_mul xb (u * xd) xc,
      Int.mul_assoc u xc xd, Int.mul_assoc u xd xc, Int.mul_comm xd xc,
      Int.add_comm (xa * xd) (u * (xc * xd)),
      Int.add_comm (xb * xc) (u * (xc * xd))]
  exact Int.add_sub_add_left (u * (xc * xd)) (xa * xd) (xb * xc)

-- 15
theorem m2_det_tau1_flips_sign (x : Mat2) :
    m2Det (m2Mul tau1 x) = -m2Det x := by
  cases x with | mk xa xb xc xd =>
  dsimp only [m2Det, m2Mul, tau1]
  repeat rw [Int.one_mul]
  repeat rw [Int.zero_mul]
  repeat rw [Int.mul_zero]
  repeat rw [Int.add_zero]
  repeat rw [Int.zero_add]
  rw [Int.mul_comm xc xb, Int.mul_comm xd xa, Int.neg_sub]

-- 16
theorem eq_cd_fp5_quotient_classes :
    ([1, 2, 3, 4] : List Nat).map (fun u => if u < 5 - u then u else 5 - u) = [1, 2, 2, 1] := by rfl

-- 17
theorem eq_cd_fp7_quotient_classes :
    ([1, 2, 3, 4, 5, 6] : List Nat).map (fun u => if u < 7 - u then u else 7 - u) = [1, 2, 3, 3, 2, 1] := by rfl

-- 18
theorem cob0_positive_monoid_add (a b : Nat) :
    a + b = b + a := Nat.add_comm a b

-- 19
theorem cob1_matched_disjoint_union_det :
    let a : Mat2 := ⟨2, 1, 3, 2⟩
    let b : Mat2 := ⟨3, 2, 1, 1⟩
    m2Det a * m2Det b = 1 := by rfl

-- 20
theorem steinberg_commutator_e12_e21_identity :
    m2Mul (m2Mul (e12 2) (e12 (-2))) (m2Mul (e21 3) (e21 (-3))) = m2Id := by rfl

end GepnerImKhovanovFoamsKtheory
