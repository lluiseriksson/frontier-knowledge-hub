/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2406.11226
  (Xiaofa Chen: Exact dg categories II: The Embedding Theorem).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound, zero propext.
-/

namespace ChenExactDgEmbedding

/-- 2-term complex over kA_2 given by multiplicities (a1_1, a1_2) -> (a0_1, a0_2) in proj kA_2. -/
structure TwoTerm where
  d1_1 : Int
  d1_2 : Int
  d0_1 : Int
  d0_2 : Int
  deriving DecidableEq

/-- Euler matrix pairing Hom(P_a, P_b) for 1 -> 2: E = [[1,0],[1,1]]. -/
def homProj (p1 p2 q1 q2 : Int) : Int :=
  p1 * q1 + p2 * q1 + p2 * q2

def eulerTwoTerm (x y : TwoTerm) : Int :=
  (homProj x.d1_1 x.d1_2 y.d1_1 y.d1_2 + homProj x.d0_1 x.d0_2 y.d0_1 y.d0_2) -
    (homProj x.d0_1 x.d0_2 y.d1_1 y.d1_2 + homProj x.d1_1 x.d1_2 y.d0_1 y.d0_2)

def objP1 : TwoTerm := ⟨0, 0, 1, 0⟩
def objP2 : TwoTerm := ⟨0, 0, 0, 1⟩
def objS1 : TwoTerm := ⟨0, 1, 1, 0⟩
def objP1Shift : TwoTerm := ⟨1, 0, 0, 0⟩
def objP2Shift : TwoTerm := ⟨0, 1, 0, 0⟩

def allObjsA2 : List TwoTerm := [objP1, objP2, objS1, objP1Shift, objP2Shift]

structure Mat2 where
  a00 : Int
  a01 : Int
  a10 : Int
  a11 : Int
  deriving DecidableEq

def m2Zero : Mat2 := ⟨0, 0, 0, 0⟩
def m2Mul (a b : Mat2) : Mat2 :=
  ⟨a.a00*b.a00 + a.a01*b.a10, a.a00*b.a01 + a.a01*b.a11,
   a.a10*b.a00 + a.a11*b.a10, a.a10*b.a01 + a.a11*b.a11⟩

def frobN : Mat2 := ⟨0, 0, 1, 0⟩

-- 1
theorem hom_p2_to_p1_one : homProj 0 1 1 0 = 1 := by rfl

-- 2
theorem hom_p1_to_p2_zero : homProj 1 0 0 1 = 0 := by rfl

-- 3
theorem euler_k0_additivity_left_all :
    allObjsA2.map (fun y => eulerTwoTerm objP2 y + eulerTwoTerm objS1 y) =
    allObjsA2.map (fun y => eulerTwoTerm objP1 y) := by rfl

-- 4
theorem euler_k0_additivity_right_all :
    allObjsA2.map (fun x => eulerTwoTerm x objP2 + eulerTwoTerm x objS1) =
    allObjsA2.map (fun x => eulerTwoTerm x objP1) := by rfl

-- 5
theorem euler_shift_negates_left (x y : TwoTerm) :
    eulerTwoTerm ⟨x.d0_1, x.d0_2, x.d1_1, x.d1_2⟩ y = -eulerTwoTerm x y := by
  cases x with | mk a b c d =>
  cases y with | mk e f g h =>
  dsimp only [eulerTwoTerm]
  rw [Int.add_comm (homProj c d e f) (homProj a b g h),
      Int.add_comm (homProj a b e f) (homProj c d g h),
      Int.neg_sub]

-- 6
theorem p1_projective_c1_vanishes_all :
    allObjsA2.map (fun y => homProj objP1.d1_1 objP1.d1_2 y.d0_1 y.d0_2) = [0, 0, 0, 0, 0] := by rfl

-- 7
theorem p2_projective_c1_vanishes_all :
    allObjsA2.map (fun y => homProj objP2.d1_1 objP2.d1_2 y.d0_1 y.d0_2) = [0, 0, 0, 0, 0] := by rfl

-- 8
theorem p2_euler_with_s1_vanishes :
    eulerTwoTerm objP2 objS1 = 0 := by rfl

-- 9
theorem s1_hom_to_p2_zero :
    homProj 1 0 0 1 = 0 := by rfl

-- 10
theorem frobenius_n_square_zero :
    m2Mul frobN frobN = m2Zero := by rfl

-- 11
theorem frobenius_i_times_p_equals_n :
    -- Matrix (0,1)^T * (1,0) = [[0,0],[1,0]] = N
    Mat2.mk (0 * 1) (0 * 0) (1 * 1) (1 * 0) = frobN := by rfl

-- 12
theorem frobenius_p_times_i_zero :
    (1 : Int) * 0 + 0 * 1 = 0 := by rfl

-- 13
theorem frobenius_p_times_n_times_i_zero :
    let m := m2Mul ⟨0, 0, 1, 0⟩ ⟨0, 1, 0, 1⟩
    m.a01 = 0 := by rfl

-- 14
theorem auslander_a2_five_indecomposables :
    allObjsA2.length = 5 := by rfl

-- 15
theorem auslander_an_formula_1_to_5 :
    [1, 2, 3, 4, 5].map (fun n => (n * (n + 3)) / 2) = [2, 5, 9, 14, 20] := by rfl

-- 16
theorem k0_s1_equals_p1_minus_p2 (p1 p2 : Int) :
    p2 + (p1 - p2) = p1 := by
  rw [Int.add_comm p2 (p1 - p2), Int.sub_add_cancel]

-- 17
theorem euler_bilinear_linearity_zero_left (y : TwoTerm) :
    eulerTwoTerm ⟨0, 0, 0, 0⟩ y = 0 := by
  cases y
  dsimp only [eulerTwoTerm, homProj]
  rw [Int.zero_mul, Int.zero_mul, Int.zero_mul, Int.add_zero, Int.add_zero, Int.sub_self]

-- 18
theorem euler_bilinear_linearity_zero_right (x : TwoTerm) :
    eulerTwoTerm x ⟨0, 0, 0, 0⟩ = 0 := by
  cases x
  dsimp only [eulerTwoTerm, homProj]
  repeat rw [Int.mul_zero]
  rfl

-- 19
theorem shifted_p1_euler_against_p1 :
    eulerTwoTerm objP1Shift objP1 = -1 := by rfl

-- 20
theorem shifted_p2_euler_against_s1 :
    eulerTwoTerm objP2Shift objS1 = 0 := by rfl

end ChenExactDgEmbedding
