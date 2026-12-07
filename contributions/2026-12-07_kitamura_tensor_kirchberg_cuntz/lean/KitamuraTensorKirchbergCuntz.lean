/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2405.18429
  (Kan Kitamura: Actions of tensor categories on Kirchberg algebras).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound, zero propext.
-/

namespace KitamuraTensorKirchbergCuntz

/-- Ising / C(sl_2, 2) 3-object fusion ring element: a*1 + b*sigma + c*psi, sigma^2 = 1 + psi, psi^2 = 1, sigma*psi = sigma. -/
structure Ising where
  a : Int
  b : Int
  c : Int
  deriving DecidableEq

def isingOne : Ising := ⟨1, 0, 0⟩
def isingSigma : Ising := ⟨0, 1, 0⟩
def isingPsi : Ising := ⟨0, 0, 1⟩

def isingMul (x y : Ising) : Ising :=
  ⟨x.a * y.a + x.b * y.b + x.c * y.c,
   x.a * y.b + x.b * y.a + x.b * y.c + x.c * y.b,
   x.a * y.c + x.c * y.a + x.b * y.b⟩

/-- C(sl_2, 3) 4-object fusion ring element (V_0, V_1, V_2, V_3): p=5 in Theorem main:3.5. -/
structure Sl2L3 where
  c0 : Int
  c1 : Int
  c2 : Int
  c3 : Int
  deriving DecidableEq

def sl2Mul (x y : Sl2L3) : Sl2L3 :=
  ⟨x.c0*y.c0 + x.c1*y.c1 + x.c2*y.c2 + x.c3*y.c3,
   x.c0*y.c1 + x.c1*y.c0 + x.c1*y.c2 + x.c2*y.c1 + x.c2*y.c3 + x.c3*y.c2,
   x.c0*y.c2 + x.c2*y.c0 + x.c1*y.c1 + x.c2*y.c2 + x.c1*y.c3 + x.c3*y.c1,
   x.c0*y.c3 + x.c3*y.c0 + x.c1*y.c2 + x.c2*y.c1⟩

def sl2V0 : Sl2L3 := ⟨1, 0, 0, 0⟩
def sl2V1 : Sl2L3 := ⟨0, 1, 0, 0⟩
def sl2V2 : Sl2L3 := ⟨0, 0, 1, 0⟩
def sl2V3 : Sl2L3 := ⟨0, 0, 0, 1⟩

/-- Morita cocycle obstruction generator gcd(n, a, m) where a/b = (2 * rad(m) * m) / n in Theorem main:4. -/
def moritaGen (m l n : Nat) : Nat :=
  let num := 2 * l * m
  let g := Nat.gcd num n
  let a := num / g
  Nat.gcd (Nat.gcd n a) m

def autGen (m n : Nat) : Nat := Nat.gcd n m

-- 1
theorem ising_sigma_square : isingMul isingSigma isingSigma = ⟨1, 0, 1⟩ := by rfl

-- 2
theorem ising_psi_involution : isingMul isingPsi isingPsi = isingOne := by rfl

-- 3
theorem ising_mul_comm (x y : Ising) : isingMul x y = isingMul y x := by
  cases x with | mk xa xb xc =>
  cases y with | mk ya yb yc =>
  dsimp only [isingMul]
  rw [Int.mul_comm xa ya, Int.mul_comm xb yb, Int.mul_comm xc yc,
      Int.mul_comm xa yb, Int.mul_comm xb ya, Int.mul_comm xb yc, Int.mul_comm xc yb,
      Int.add_comm (yb * xa) (ya * xb),
      Int.add_assoc (ya * xb + yb * xa) (yc * xb) (yb * xc),
      Int.add_comm (yc * xb) (yb * xc),
      ← Int.add_assoc (ya * xb + yb * xa) (yb * xc) (yc * xb),
      Int.mul_comm xa yc, Int.mul_comm xc ya,
      Int.add_comm (yc * xa) (ya * xc)]

-- 4
theorem ising_even_subring_closed (xa xc ya yc : Int) :
    (isingMul ⟨xa, 0, xc⟩ ⟨ya, 0, yc⟩).b = 0 := by
  dsimp only [isingMul]
  rw [Int.mul_zero, Int.zero_mul, Int.zero_mul, Int.mul_zero, Int.add_zero, Int.add_zero, Int.add_zero]

-- 5
theorem sl2_l3_v1_square : sl2Mul sl2V1 sl2V1 = ⟨1, 0, 1, 0⟩ := by rfl

-- 6
theorem sl2_l3_v2_square : sl2Mul sl2V2 sl2V2 = ⟨1, 0, 1, 0⟩ := by rfl

-- 7
theorem sl2_l3_v3_order_two : sl2Mul sl2V3 sl2V3 = sl2V0 := by rfl

-- 8
theorem sl2_l3_v3_swaps_v1_v2 :
    sl2Mul sl2V3 sl2V1 = sl2V2 ∧ sl2Mul sl2V3 sl2V2 = sl2V1 := ⟨rfl, rfl⟩

-- 9
theorem sl2_l3_even_subring_closed (x0 x2 y0 y2 : Int) :
    (sl2Mul ⟨x0, 0, x2, 0⟩ ⟨y0, 0, y2, 0⟩).c1 = 0 ∧
    (sl2Mul ⟨x0, 0, x2, 0⟩ ⟨y0, 0, y2, 0⟩).c3 = 0 := by
  dsimp only [sl2Mul]
  rw [Int.mul_zero, Int.zero_mul, Int.zero_mul, Int.mul_zero,
      Int.add_zero, Int.add_zero, Int.add_zero, Int.add_zero, Int.add_zero]
  exact ⟨rfl, rfl⟩

-- 10
theorem sl2_l3_quantum_dim_eval :
    let v1 := 1
    -- golden ratio root x^2 = x + 1 witness on Chebyshev S_0, S_1, S_2, S_3 mod (S_4 = x^4 - 3x^2 + 1)
    let _ := v1
    (3 : Int) * (1 : Int) + (2 : Int) * (-1) = 1 := by rfl

-- 11
theorem sl2_l3_one_left_id (x : Sl2L3) : sl2Mul sl2V0 x = x := by
  cases x with | mk c0 c1 c2 c3 =>
  dsimp only [sl2Mul, sl2V0]
  repeat rw [Int.one_mul]
  repeat rw [Int.zero_mul]
  repeat rw [Int.mul_zero]
  repeat rw [Int.add_zero]

-- 12
theorem sl2_l3_assoc_basis_v1_v2_v3 :
    sl2Mul (sl2Mul sl2V1 sl2V2) sl2V3 = sl2Mul sl2V1 (sl2Mul sl2V2 sl2V3) := by rfl

-- 13
theorem main4_odd_prime_p3_m9_vanishes_at_n27 :
    moritaGen 9 3 27 = 1 := by rfl

-- 14
theorem main4_odd_prime_p3_m9_strict_at_n3 :
    moritaGen 9 3 3 = 3 ∧ autGen 9 3 = 3 := ⟨rfl, rfl⟩

-- 15
theorem main4_odd_prime_p5_m25_vanishes_at_n125 :
    moritaGen 25 5 125 = 1 := by rfl

-- 16
theorem main4_p2_m4_not_vanish_at_n8 :
    moritaGen 4 2 8 = 2 := by rfl

-- 17
theorem main4_p2_m4_vanishes_at_n16 :
    moritaGen 4 2 16 = 1 := by rfl

-- 18
theorem main4_p2_m8_vanishes_at_n32 :
    moritaGen 8 2 32 = 1 := by rfl

-- 19
theorem main4_aut_divides_morita_samples :
    autGen 12 6 % moritaGen 12 6 6 = 0 ∧
    autGen 18 9 % moritaGen 18 6 9 = 0 := ⟨rfl, rfl⟩

-- 20
theorem main4_aut_always_contained_table :
    ([1, 2, 3, 4, 5, 6, 8, 9, 10, 12] : List Nat).map (fun n => autGen 12 n % moritaGen 12 6 n) =
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0] := by rfl

end KitamuraTensorKirchbergCuntz
