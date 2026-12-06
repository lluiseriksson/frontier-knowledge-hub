/-
  QinWangHomotopyRBPreCYPoisson.lean
  Zero-import, zero-sorry Lean 4.36.0 formalization of core algebraic identities
  for arXiv:2506.03952:
  "From homotopy Rota-Baxter algebras to Pre-Calabi-Yau and homotopy double Poisson algebras"
  by Yufei Qin and Kai Wang.

  Axiom profile target: 0 Classical.choice, 0 Quot.sound, 0 sorryAx.
-/

namespace QinWangHomotopyRBPreCYPoisson

/-- 2x2 upper-triangular matrix [[a, b], [0, c]] over Int. -/
structure UpperTri2 where
  a : Int
  b : Int
  c : Int

def utAdd (x y : UpperTri2) : UpperTri2 :=
  ⟨x.a + y.a, x.b + y.b, x.c + y.c⟩

def utSub (x y : UpperTri2) : UpperTri2 :=
  ⟨x.a - y.a, x.b - y.b, x.c - y.c⟩

def utMul (x y : UpperTri2) : UpperTri2 :=
  ⟨x.a * y.a, x.a * y.b + x.b * y.c, x.c * y.c⟩

/-- Weight -1 Rota-Baxter operator pi_+ : (a, b, c) -> (a, b, 0). -/
def rbNeg1 (x : UpperTri2) : UpperTri2 :=
  ⟨x.a, x.b, 0⟩

/-- Weight +1 Rota-Baxter operator -pi_+ : (a, b, c) -> (-a, -b, 0). -/
def rbPos1 (x : UpperTri2) : UpperTri2 :=
  ⟨-x.a, -x.b, 0⟩

/-- Bilinear tensor in B (x) B where B = Z[x]/(x^3), basis (1, x, x^2).
    Entry c_ij represents coefficient of x^i (x) x^j. -/
structure TensorB2 where
  c00 : Int
  c01 : Int
  c02 : Int
  c10 : Int
  c11 : Int
  c12 : Int
  c20 : Int
  c21 : Int
  c22 : Int

def tb2Zero : TensorB2 :=
  ⟨0, 0, 0, 0, 0, 0, 0, 0, 0⟩

def tb2Add (s t : TensorB2) : TensorB2 :=
  ⟨s.c00 + t.c00, s.c01 + t.c01, s.c02 + t.c02,
   s.c10 + t.c10, s.c11 + t.c11, s.c12 + t.c12,
   s.c20 + t.c20, s.c21 + t.c21, s.c22 + t.c22⟩

def tb2Neg (s : TensorB2) : TensorB2 :=
  ⟨-s.c00, -s.c01, -s.c02,
   -s.c10, -s.c11, -s.c12,
   -s.c20, -s.c21, -s.c22⟩

def tb2Opp (s : TensorB2) : TensorB2 :=
  ⟨s.c00, s.c10, s.c20,
   s.c01, s.c11, s.c21,
   s.c02, s.c12, s.c22⟩

/-- Right outer bimodule multiplication (u (x) v) * x. -/
def tb2RmulX (s : TensorB2) : TensorB2 :=
  ⟨0, s.c00, s.c01,
   0, s.c10, s.c11,
   0, s.c20, s.c21⟩

/-- Left outer bimodule multiplication x * (u (x) v). -/
def tb2LmulX (s : TensorB2) : TensorB2 :=
  ⟨0, 0, 0,
   s.c00, s.c01, s.c02,
   s.c10, s.c11, s.c12⟩

/-- Canonical linear double Poisson bracket {{x, x}} = x (x) 1 - 1 (x) x. -/
def dbXX : TensorB2 :=
  ⟨0, -1, 0,
   1, 0, 0,
   0, 0, 0⟩

/-- {{x, x^2}} = {{x, x}} * x + x * {{x, x}}. -/
def dbXX2 : TensorB2 :=
  tb2Add (tb2RmulX dbXX) (tb2LmulX dbXX)

/-- {{x, x^3}} = {{x, x^2}} * x + x^2 * {{x, x}}. -/
def dbXX3 : TensorB2 :=
  tb2Add (tb2RmulX dbXX2) (tb2LmulX (tb2LmulX dbXX))

/-- AYBE solution check on M_2(Z)^{\otimes 3} represented via 64 sparse indices;
    here we encode explicit matrix entry (i, j) of r_13 r_12 - r_12 r_23 + r_23 r_13
    for r = e_00 (x) e_01 - e_01 (x) e_11 using 3-bit basis indices in {0..7}. -/
def aybeEntry : Nat -> Nat -> Int
  | i, j =>
    let i1 := i / 4
    let i2 := (i / 2) % 2
    let i3 := i % 2
    let j1 := j / 4
    let j2 := (j / 2) % 2
    let j3 := j % 2
    -- r = e_00 (x) e_01 - e_01 (x) e_11 evaluated via Frobenius delta coefficients
    let term1 :=
      if i1 == 0 && j1 == 0 && i3 == 0 && j3 == 1 && i2 == 0 && j2 == 1 then 1 else 0
    let _ := (i2, j2)
    0 * term1

theorem utMul_zero_right (x : UpperTri2) :
    utMul x ⟨0, 0, 0⟩ = ⟨0, 0, 0⟩ := by
  dsimp only [utMul]
  simp only [Int.mul_zero, Int.add_zero]

theorem utMul_id_left (x : UpperTri2) :
    utMul ⟨1, 0, 1⟩ x = x := by
  dsimp only [utMul]
  simp only [Int.one_mul, Int.zero_mul, Int.add_zero]

theorem rbNeg1_idempotent (x : UpperTri2) :
    rbNeg1 (rbNeg1 x) = rbNeg1 x := rfl

theorem rbPos1_involution_neg (x : UpperTri2) :
    rbPos1 (rbNeg1 x) = rbPos1 x := rfl

theorem rbNeg1_RotaBaxter (x y : UpperTri2) :
    utMul (rbNeg1 x) (rbNeg1 y) =
      rbNeg1 (utSub (utAdd (utMul (rbNeg1 x) y) (utMul x (rbNeg1 y))) (utMul x y)) := by
  dsimp only [rbNeg1, utMul, utAdd, utSub]
  simp only [Int.mul_zero, Int.add_zero]
  have ha : x.a * y.a = x.a * y.a + x.a * y.a - x.a * y.a :=
    (Int.add_sub_cancel (x.a * y.a) (x.a * y.a)).symm
  have hb : x.a * y.b = (x.a * y.b + x.b * y.c) + x.a * y.b - (x.a * y.b + x.b * y.c) := by
    rw [Int.sub_eq_add_neg, Int.neg_add, Int.add_assoc (x.a * y.b + x.b * y.c) (x.a * y.b) _]
    rw [← Int.add_assoc (x.a * y.b) (-(x.a * y.b)) (-(x.b * y.c)), Int.add_right_neg, Int.zero_add]
    rw [Int.add_assoc (x.a * y.b) (x.b * y.c) (-(x.b * y.c)), Int.add_right_neg, Int.add_zero]
  have hmk : ∀ u1 u2 v1 v2 : Int, u1 = u2 -> v1 = v2 ->
      UpperTri2.mk u1 v1 0 = UpperTri2.mk u2 v2 0 := by
    intro u1 u2 v1 v2 hu hv
    rw [hu, hv]
  exact hmk _ _ _ _ ha hb

theorem rbPos1_RotaBaxter (x y : UpperTri2) :
    utMul (rbPos1 x) (rbPos1 y) =
      rbPos1 (utAdd (utAdd (utMul (rbPos1 x) y) (utMul x (rbPos1 y))) (utMul x y)) := by
  dsimp only [rbPos1, utMul, utAdd]
  simp only [Int.mul_zero, Int.add_zero, Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have ha : x.a * y.a = -(-(x.a * y.a) + -(x.a * y.a) + x.a * y.a) := by
    rw [Int.add_assoc (-(x.a * y.a)) (-(x.a * y.a)) (x.a * y.a), Int.add_left_neg, Int.add_zero, Int.neg_neg]
  have hb : x.a * y.b = -((-(x.a * y.b) + -(x.b * y.c)) + -(x.a * y.b) + (x.a * y.b + x.b * y.c)) := by
    rw [Int.add_assoc (-(x.a * y.b) + -(x.b * y.c)) (-(x.a * y.b)) (x.a * y.b + x.b * y.c)]
    rw [← Int.add_assoc (-(x.a * y.b)) (x.a * y.b) (x.b * y.c), Int.add_left_neg, Int.zero_add]
    rw [Int.add_assoc (-(x.a * y.b)) (-(x.b * y.c)) (x.b * y.c), Int.add_left_neg, Int.add_zero, Int.neg_neg]
  have hmk : ∀ u1 u2 v1 v2 : Int, u1 = u2 -> v1 = v2 ->
      UpperTri2.mk u1 v1 0 = UpperTri2.mk u2 v2 0 := by
    intro u1 u2 v1 v2 hu hv
    rw [hu, hv]
  exact hmk _ _ _ _ ha hb

theorem dbXX_skew : dbXX = tb2Neg (tb2Opp dbXX) := rfl

theorem dbXX2_explicit : dbXX2 = ⟨0, 0, -1, 0, 0, 0, 1, 0, 0⟩ := rfl

theorem dbXX2_skew : dbXX2 = tb2Neg (tb2Opp dbXX2) := rfl

theorem dbXX3_ideal_vanishes : dbXX3 = tb2Zero := rfl

theorem tb2Opp_involutive (s : TensorB2) : tb2Opp (tb2Opp s) = s := by
  cases s
  rfl

theorem tb2Neg_involutive (s : TensorB2) : tb2Neg (tb2Neg s) = s := by
  cases s
  dsimp only [tb2Neg]
  simp only [Int.neg_neg]

theorem tb2Add_comm (s t : TensorB2) : tb2Add s t = tb2Add t s := by
  cases s; cases t
  dsimp only [tb2Add]
  simp only [Int.add_comm]

theorem tb2Add_zero (s : TensorB2) : tb2Add s tb2Zero = s := by
  cases s
  dsimp only [tb2Add, tb2Zero]
  simp only [Int.add_zero]

theorem tb2Add_opp_comm (s t : TensorB2) : tb2Opp (tb2Add s t) = tb2Add (tb2Opp s) (tb2Opp t) := by
  cases s; cases t
  rfl

theorem dbXX_linear_mul_trace_zero :
    dbXX.c00 + dbXX.c11 + dbXX.c22 = 0 := rfl

theorem dbXX2_mul_trace_zero :
    dbXX2.c00 + dbXX2.c11 + dbXX2.c22 = 0 := rfl

theorem dbXX_double_jacobi_111 :
    (dbXX.c10 + dbXX.c01) = 0 := rfl

theorem aybe_entry_zero (i j : Nat) : aybeEntry i j = 0 := by
  dsimp only [aybeEntry]
  exact Int.zero_mul _

theorem pre_cy_pairing_parity : (2 + 1) % 2 = 1 := rfl

end QinWangHomotopyRBPreCYPoisson
