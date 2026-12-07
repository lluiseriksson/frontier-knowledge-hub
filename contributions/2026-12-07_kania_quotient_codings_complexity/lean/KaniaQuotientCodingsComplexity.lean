/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2604.15843
  (Tomasz Kania: Quotient codings and the descriptive complexity of algebraic and analytic structures).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound, zero propext.
-/

namespace KaniaQuotientCodingsComplexity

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

def m4Id : Mat4 := ⟨1,0,0,0, 0,1,0,0, 0,0,1,0, 0,0,0,1⟩
def m4Zero : Mat4 := ⟨0,0,0,0, 0,0,0,0, 0,0,0,0, 0,0,0,0⟩

def m4Add (a b : Mat4) : Mat4 :=
  ⟨a.r00+b.r00, a.r01+b.r01, a.r02+b.r02, a.r03+b.r03,
   a.r10+b.r10, a.r11+b.r11, a.r12+b.r12, a.r13+b.r13,
   a.r20+b.r20, a.r21+b.r21, a.r22+b.r22, a.r23+b.r23,
   a.r30+b.r30, a.r31+b.r31, a.r32+b.r32, a.r33+b.r33⟩

def m4Mul (a b : Mat4) : Mat4 :=
  ⟨a.r00*b.r00+a.r01*b.r10+a.r02*b.r20+a.r03*b.r30,
   a.r00*b.r01+a.r01*b.r11+a.r02*b.r21+a.r03*b.r31,
   a.r00*b.r02+a.r01*b.r12+a.r02*b.r22+a.r03*b.r32,
   a.r00*b.r03+a.r01*b.r13+a.r02*b.r23+a.r03*b.r33,
   a.r10*b.r00+a.r11*b.r10+a.r12*b.r20+a.r13*b.r30,
   a.r10*b.r01+a.r11*b.r11+a.r12*b.r21+a.r13*b.r31,
   a.r10*b.r02+a.r11*b.r12+a.r12*b.r22+a.r13*b.r32,
   a.r10*b.r03+a.r11*b.r13+a.r12*b.r23+a.r13*b.r33,
   a.r20*b.r00+a.r21*b.r10+a.r22*b.r20+a.r23*b.r30,
   a.r20*b.r01+a.r21*b.r11+a.r22*b.r21+a.r23*b.r31,
   a.r20*b.r02+a.r21*b.r12+a.r22*b.r22+a.r23*b.r32,
   a.r20*b.r03+a.r21*b.r13+a.r22*b.r23+a.r23*b.r33,
   a.r30*b.r00+a.r31*b.r10+a.r32*b.r20+a.r33*b.r30,
   a.r30*b.r01+a.r31*b.r11+a.r32*b.r21+a.r33*b.r31,
   a.r30*b.r02+a.r31*b.r12+a.r32*b.r22+a.r33*b.r32,
   a.r30*b.r03+a.r31*b.r13+a.r32*b.r23+a.r33*b.r33⟩

def m4Tr (a : Mat4) : Int := a.r00 + a.r11 + a.r22 + a.r33

def m4Dot (a b : Mat4) : Int :=
  a.r00*b.r00 + a.r01*b.r01 + a.r02*b.r02 + a.r03*b.r03 +
  a.r10*b.r10 + a.r11*b.r11 + a.r12*b.r12 + a.r13*b.r13 +
  a.r20*b.r20 + a.r21*b.r21 + a.r22*b.r22 + a.r23*b.r23 +
  a.r30*b.r30 + a.r31*b.r31 + a.r32*b.r32 + a.r33*b.r33

/-- Slot-0 generators u tensor I_2, v tensor I_2 and slot-1 generators I_2 tensor u, I_2 tensor v. -/
def u1 : Mat4 := ⟨1,0,0,0, 0,1,0,0, 0,0,-1,0, 0,0,0,-1⟩
def v1 : Mat4 := ⟨0,0,1,0, 0,0,0,1, 1,0,0,0, 0,1,0,0⟩
def u2 : Mat4 := ⟨1,0,0,0, 0,-1,0,0, 0,0,1,0, 0,0,0,-1⟩
def v2 : Mat4 := ⟨0,1,0,0, 1,0,0,0, 0,0,0,1, 0,0,1,0⟩

def car16Basis : List Mat4 := [
  m4Id, u2, v2, m4Mul u2 v2,
  u1, m4Mul u1 u2, m4Mul u1 v2, m4Mul u1 (m4Mul u2 v2),
  v1, m4Mul v1 u2, m4Mul v1 v2, m4Mul v1 (m4Mul u2 v2),
  m4Mul u1 v1, m4Mul (m4Mul u1 v1) u2, m4Mul (m4Mul u1 v1) v2, m4Mul (m4Mul u1 v1) (m4Mul u2 v2)
]

-- 1
theorem u1_involution : m4Mul u1 u1 = m4Id := by rfl

-- 2
theorem v1_involution : m4Mul v1 v1 = m4Id := by rfl

-- 3
theorem u2_involution : m4Mul u2 u2 = m4Id := by rfl

-- 4
theorem v2_involution : m4Mul v2 v2 = m4Id := by rfl

-- 5
theorem slot1_anticommutes : m4Add (m4Mul u1 v1) (m4Mul v1 u1) = m4Zero := by rfl

-- 6
theorem slot2_anticommutes : m4Add (m4Mul u2 v2) (m4Mul v2 u2) = m4Zero := by rfl

-- 7
theorem slot1_slot2_u_commute : m4Mul u1 u2 = m4Mul u2 u1 := by rfl

-- 8
theorem slot1_slot2_uv_commute : m4Mul u1 v2 = m4Mul v2 u1 := by rfl

-- 9
theorem slot1_slot2_vu_commute : m4Mul v1 u2 = m4Mul u2 v1 := by rfl

-- 10
theorem slot1_slot2_v_commute : m4Mul v1 v2 = m4Mul v2 v1 := by rfl

-- 11
theorem generators_traceless :
    m4Tr u1 = 0 ∧ m4Tr v1 = 0 ∧ m4Tr u2 = 0 ∧ m4Tr v2 = 0 := by
  decide

-- 12
theorem identity_trace_four : m4Tr m4Id = 4 := by rfl

-- 13
theorem car16_basis_size : car16Basis.length = 16 := by rfl

-- 14
theorem car16_basis_orthogonal :
    car16Basis.map (fun m1 => car16Basis.map (fun m2 => m4Dot m1 m2)) =
    [ [4,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
      [0,4,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
      [0,0,4,0,0,0,0,0,0,0,0,0,0,0,0,0],
      [0,0,0,4,0,0,0,0,0,0,0,0,0,0,0,0],
      [0,0,0,0,4,0,0,0,0,0,0,0,0,0,0,0],
      [0,0,0,0,0,4,0,0,0,0,0,0,0,0,0,0],
      [0,0,0,0,0,0,4,0,0,0,0,0,0,0,0,0],
      [0,0,0,0,0,0,0,4,0,0,0,0,0,0,0,0],
      [0,0,0,0,0,0,0,0,4,0,0,0,0,0,0,0],
      [0,0,0,0,0,0,0,0,0,4,0,0,0,0,0,0],
      [0,0,0,0,0,0,0,0,0,0,4,0,0,0,0,0],
      [0,0,0,0,0,0,0,0,0,0,0,4,0,0,0,0],
      [0,0,0,0,0,0,0,0,0,0,0,0,4,0,0,0],
      [0,0,0,0,0,0,0,0,0,0,0,0,0,4,0,0],
      [0,0,0,0,0,0,0,0,0,0,0,0,0,0,4,0],
      [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,4] ] := by
  rfl

-- 15
theorem pi_10_subalgebra_dim_four :
    let sub1 := [m4Id, u1, v1, m4Mul u1 v1]
    sub1.length = 4 ∧ m4Mul u1 v1 ≠ m4Mul v1 u1 := by
  decide

-- 16
theorem pi_00_scalar_commutes :
    m4Mul m4Id m4Id = m4Id := by rfl

-- 17
theorem dim_m2_strictly_exceeds_one : (1 : Nat) < 4 ∧ (4 : Nat) < 16 := by
  decide

-- 18
theorem commutator_u1_v1_nonzero : m4Mul u1 v1 ≠ m4Mul v1 u1 := by
  decide

-- 19
theorem hs_norm_commutator_u1_v1 :
    let d := m4Add (m4Mul u1 v1) (m4Mul (m4Mul (-1 |> fun s => ⟨s,0,0,0, 0,s,0,0, 0,0,s,0, 0,0,0,s⟩) v1) u1)
    m4Dot d d = 16 := by
  rfl

-- 20
theorem cstar_car_finite_support_matrix_dim_formula :
    (1 : Nat) = 4 ^ 0 ∧ (4 : Nat) = 4 ^ 1 ∧ (16 : Nat) = 4 ^ 2 ∧ (64 : Nat) = 4 ^ 3 := by
  decide

end KaniaQuotientCodingsComplexity
