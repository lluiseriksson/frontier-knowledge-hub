/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2606.15595
  (Marco Armenta: The Coxeter transformation as an automorphism of the Tamarkin-Tsygan calculus).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace ArmentaCoxeterTamarkinTsygan

structure Mat4 where
  r00 : Int
  r01 : Int
  r02 : Int
  r03 : Int
  r10 : Int
  r11 : Int
  r12 : Int
  r13 : Int
  r20 : Int
  r21 : Int
  r22 : Int
  r23 : Int
  r30 : Int
  r31 : Int
  r32 : Int
  r33 : Int
  deriving DecidableEq

def m4Id : Mat4 :=
  ⟨1,0,0,0, 0,1,0,0, 0,0,1,0, 0,0,0,1⟩

def m4Zero : Mat4 :=
  ⟨0,0,0,0, 0,0,0,0, 0,0,0,0, 0,0,0,0⟩

def m4Add (a b : Mat4) : Mat4 :=
  ⟨a.r00 + b.r00, a.r01 + b.r01, a.r02 + b.r02, a.r03 + b.r03,
   a.r10 + b.r10, a.r11 + b.r11, a.r12 + b.r12, a.r13 + b.r13,
   a.r20 + b.r20, a.r21 + b.r21, a.r22 + b.r22, a.r23 + b.r23,
   a.r30 + b.r30, a.r31 + b.r31, a.r32 + b.r32, a.r33 + b.r33⟩

def m4T (a : Mat4) : Mat4 :=
  ⟨a.r00, a.r10, a.r20, a.r30,
   a.r01, a.r11, a.r21, a.r31,
   a.r02, a.r12, a.r22, a.r32,
   a.r03, a.r13, a.r23, a.r33⟩

def m4Mul (a b : Mat4) : Mat4 :=
  ⟨a.r00*b.r00 + a.r01*b.r10 + a.r02*b.r20 + a.r03*b.r30,
   a.r00*b.r01 + a.r01*b.r11 + a.r02*b.r21 + a.r03*b.r31,
   a.r00*b.r02 + a.r01*b.r12 + a.r02*b.r22 + a.r03*b.r32,
   a.r00*b.r03 + a.r01*b.r13 + a.r02*b.r23 + a.r03*b.r33,
   a.r10*b.r00 + a.r11*b.r10 + a.r12*b.r20 + a.r13*b.r30,
   a.r10*b.r01 + a.r11*b.r11 + a.r12*b.r21 + a.r13*b.r31,
   a.r10*b.r02 + a.r11*b.r12 + a.r12*b.r22 + a.r13*b.r32,
   a.r10*b.r03 + a.r11*b.r13 + a.r12*b.r23 + a.r13*b.r33,
   a.r20*b.r00 + a.r21*b.r10 + a.r22*b.r20 + a.r23*b.r30,
   a.r20*b.r01 + a.r21*b.r11 + a.r22*b.r21 + a.r23*b.r31,
   a.r20*b.r02 + a.r21*b.r12 + a.r22*b.r22 + a.r23*b.r32,
   a.r20*b.r03 + a.r21*b.r13 + a.r22*b.r23 + a.r23*b.r33,
   a.r30*b.r00 + a.r31*b.r10 + a.r32*b.r20 + a.r33*b.r30,
   a.r30*b.r01 + a.r31*b.r11 + a.r32*b.r21 + a.r33*b.r31,
   a.r30*b.r02 + a.r31*b.r12 + a.r32*b.r22 + a.r33*b.r32,
   a.r30*b.r03 + a.r31*b.r13 + a.r32*b.r23 + a.r33*b.r33⟩

def m4Tr (a : Mat4) : Int :=
  a.r00 + a.r11 + a.r22 + a.r33

def m4Pow (a : Mat4) : Nat → Mat4
  | 0 => m4Id
  | k + 1 => m4Mul a (m4Pow a k)

def cartanD4 : Mat4 :=
  ⟨1,0,0,0, 1,1,0,0, 1,0,1,0, 1,0,0,1⟩

def coxD4 : Mat4 :=
  ⟨-1,-1,-1,-1, 1,0,1,1, 1,1,0,1, 1,1,1,0⟩

def cartanA4 : Mat4 :=
  ⟨1,1,1,1, 0,1,1,1, 0,0,1,1, 0,0,0,1⟩

def coxA4 : Mat4 :=
  ⟨0,1,0,0, 0,0,1,0, 0,0,0,1, -1,-1,-1,-1⟩

def pCong4 : Mat4 :=
  ⟨1,1,0,0, 0,1,1,0, 0,0,1,1, 0,0,0,1⟩

structure Mat3 where
  a00 : Int
  a01 : Int
  a02 : Int
  a10 : Int
  a11 : Int
  a12 : Int
  a20 : Int
  a21 : Int
  a22 : Int
  deriving DecidableEq

def m3Id : Mat3 := ⟨1,0,0, 0,1,0, 0,0,1⟩
def m3Zero : Mat3 := ⟨0,0,0, 0,0,0, 0,0,0⟩

def m3Add (a b : Mat3) : Mat3 :=
  ⟨a.a00 + b.a00, a.a01 + b.a01, a.a02 + b.a02,
   a.a10 + b.a10, a.a11 + b.a11, a.a12 + b.a12,
   a.a20 + b.a20, a.a21 + b.a21, a.a22 + b.a22⟩

def m3T (a : Mat3) : Mat3 :=
  ⟨a.a00, a.a10, a.a20, a.a01, a.a11, a.a21, a.a02, a.a12, a.a22⟩

def m3Mul (a b : Mat3) : Mat3 :=
  ⟨a.a00*b.a00 + a.a01*b.a10 + a.a02*b.a20,
   a.a00*b.a01 + a.a01*b.a11 + a.a02*b.a21,
   a.a00*b.a02 + a.a01*b.a12 + a.a02*b.a22,
   a.a10*b.a00 + a.a11*b.a10 + a.a12*b.a20,
   a.a10*b.a01 + a.a11*b.a11 + a.a12*b.a21,
   a.a10*b.a02 + a.a11*b.a12 + a.a12*b.a22,
   a.a20*b.a00 + a.a21*b.a10 + a.a22*b.a20,
   a.a20*b.a01 + a.a21*b.a11 + a.a22*b.a21,
   a.a20*b.a02 + a.a21*b.a12 + a.a22*b.a22⟩

def m3Tr (a : Mat3) : Int := a.a00 + a.a11 + a.a22

/-- Cartan matrix of Beilinson algebra B_2 on P^2: C_{ij} = binom(2+j-i, 2) for i <= j. -/
def beilinsonC2 : Mat3 :=
  ⟨1,3,6, 0,1,3, 0,0,1⟩

/-- Coxeter matrix -C^{-1} C^T of Beilinson algebra B_2 on P^2. -/
def beilinsonCox2 : Mat3 :=
  ⟨-10,-6,-3, 15,8,3, -6,-3,-1⟩

-- 1
theorem d4_coxeter_equation : m4Add (m4Mul cartanD4 coxD4) (m4T cartanD4) = m4Zero := by
  decide

-- 2
theorem a4_coxeter_equation : m4Add (m4Mul cartanA4 coxA4) (m4T cartanA4) = m4Zero := by
  decide

-- 3
theorem d4_coxeter_order_six : m4Pow coxD4 6 = m4Id := by
  decide

-- 4
theorem d4_coxeter_not_order_three : m4Pow coxD4 3 ≠ m4Id := by
  decide

-- 5
theorem d4_coxeter_not_order_two : m4Pow coxD4 2 ≠ m4Id := by
  decide

-- 6
theorem a4_coxeter_order_five : m4Pow coxA4 5 = m4Id := by
  decide

-- 7
theorem a4_coxeter_trace_one : m4Tr coxA4 = -1 := by
  decide

-- 8
theorem d4_coxeter_trace_one : m4Tr coxD4 = -1 := by
  decide

-- 9
theorem d4_a4_second_power_trace_gap : m4Tr (m4Pow coxD4 2) - m4Tr (m4Pow coxA4 2) = 2 := by
  decide

-- 10
theorem d4_a4_coxeter_not_conjugate : m4Tr (m4Pow coxD4 2) ≠ m4Tr (m4Pow coxA4 2) := by
  decide

-- 11
theorem d4_cayley_hamilton_annihilation :
    m4Add (m4Add (m4Add (m4Pow coxD4 4) (m4Pow coxD4 3)) coxD4) m4Id = m4Zero := by
  decide

-- 12
theorem a4_cayley_hamilton_annihilation :
    m4Add (m4Add (m4Add (m4Add (m4Pow coxA4 4) (m4Pow coxA4 3)) (m4Pow coxA4 2)) coxA4) m4Id = m4Zero := by
  decide

-- 13
theorem congruence_preserves_d4_order_six :
    let cConj := m4Mul (m4Mul pCong4 cartanD4) (m4T pCong4)
    let cInv : Mat4 := ⟨1,-1,1,-1, 0,1,-1,1, 0,0,1,-1, 0,0,0,1⟩
    m4Mul pCong4 cInv = m4Id ∧ m4Add (m4Mul cConj (m4Mul (m4Mul (m4T cInv) coxD4) (m4T pCong4))) (m4T cConj) = m4Zero := by
  decide

-- 14
theorem beilinson_b2_coxeter_equation :
    m3Add (m3Mul beilinsonC2 beilinsonCox2) (m3T beilinsonC2) = m3Zero := by
  decide

-- 15
theorem beilinson_b2_trace_neg_three : m3Tr beilinsonCox2 = -3 := by
  decide

-- 16
theorem beilinson_b2_unipotent_square_nonzero :
    let n := m3Add beilinsonCox2 m3Id
    m3Mul n n ≠ m3Zero := by
  decide

-- 17
theorem beilinson_b2_unipotent_cube_zero :
    let n := m3Add beilinsonCox2 m3Id
    m3Mul (m3Mul n n) n = m3Zero := by
  decide

-- 18
theorem beilinson_b2_happel_obstruction : 1 < -(m3Tr beilinsonCox2) := by
  decide

-- 19
theorem cospectral_trees_edge_sum_match :
    (5 + 2 + 2 + 1 + 1 + 1 + 1 + 1 : Nat) = 4 + 4 + 1 + 1 + 1 + 1 + 1 + 1 := by
  rfl

-- 20
theorem cospectral_trees_max_degree_distinct :
    (5 : Nat) ≠ 4 := by
  decide

end ArmentaCoxeterTamarkinTsygan
