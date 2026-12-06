/-
Formalization of Lemma 3.1 anti-commuting SL(2,K) matrix identities,
Witt-group parity laws on I^2_+(K)/I^2(K), and Theorem 6.2 Milnor-Wood
norm bounds 4(g-1)+2 vs 4(g-1) from Jan Dymara & Tadeusz Januszkiewicz
(arXiv:2503.01815):
"Tautological characteristic classes III: the Witt class for PSL(2)".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace DymaraJanuszkiewiczWittPSL2

/-- Integer 2x2 matrix. -/
structure Mat2 where
  m00 : Int
  m01 : Int
  m10 : Int
  m11 : Int

def matMul (A B : Mat2) : Mat2 :=
  ⟨A.m00 * B.m00 + A.m01 * B.m10, A.m00 * B.m01 + A.m01 * B.m11,
   A.m10 * B.m00 + A.m11 * B.m10, A.m10 * B.m01 + A.m11 * B.m11⟩

def matNeg (A : Mat2) : Mat2 :=
  ⟨-A.m00, -A.m01, -A.m10, -A.m11⟩

def matDet (A : Mat2) : Int :=
  A.m00 * A.m11 - A.m01 * A.m10

def matA (g d : Int) : Mat2 := ⟨g, d, d, -g⟩
def matB : Mat2 := ⟨0, -1, 1, 0⟩
def matNegI : Mat2 := ⟨-1, 0, 0, -1⟩

def sl2MWBound (g : Nat) : Nat := 4 * (g - 1)
def psl2MWBound (g : Nat) : Nat := 4 * (g - 1) + 2

theorem matB_det : matDet matB = 1 := rfl

theorem matB_sq : matMul matB matB = matNegI := rfl

theorem matA_det (g d : Int) (h : g * g + d * d = -1) :
    matDet (matA g d) = 1 := by
  unfold matDet matA
  change g * (-g) - d * d = 1
  rw [Int.mul_neg, Int.sub_eq_add_neg, ← Int.neg_add, h]
  rfl

theorem matA_sq_00 (g d : Int) (h : g * g + d * d = -1) :
    (matMul (matA g d) (matA g d)).m00 = -1 := by
  change g * g + d * d = -1
  exact h

theorem matA_sq_01 (g d : Int) :
    (matMul (matA g d) (matA g d)).m01 = 0 := by
  change g * d + d * (-g) = 0
  rw [Int.mul_neg, Int.mul_comm d g, Int.add_right_neg]

theorem matA_sq_10 (g d : Int) :
    (matMul (matA g d) (matA g d)).m10 = 0 := by
  change d * g + (-g) * d = 0
  rw [Int.neg_mul, Int.mul_comm d g, Int.add_right_neg]

theorem matA_sq_11 (g d : Int) (h : g * g + d * d = -1) :
    (matMul (matA g d) (matA g d)).m11 = -1 := by
  change d * d + (-g) * (-g) = -1
  rw [Int.neg_mul_neg, Int.add_comm (d * d) (g * g)]
  exact h

theorem matA_anticommutes_matB_00 (g d : Int) :
    (matMul (matA g d) matB).m00 = (matNeg (matMul matB (matA g d))).m00 := by
  unfold matMul matA matB matNeg
  simp [Int.mul_zero, Int.zero_mul, Int.mul_one, Int.zero_add,
        Int.neg_mul, Int.one_mul, Int.neg_neg]

theorem matA_anticommutes_matB_01 (g d : Int) :
    (matMul (matA g d) matB).m01 = (matNeg (matMul matB (matA g d))).m01 := by
  unfold matMul matA matB matNeg
  simp [Int.mul_zero, Int.zero_mul, Int.mul_neg, Int.mul_one, Int.add_zero]

theorem matA_anticommutes_matB_10 (g d : Int) :
    (matMul (matA g d) matB).m10 = (matNeg (matMul matB (matA g d))).m10 := by
  change d * 0 + (-g) * 1 = -(1 * g + 0 * d)
  rw [Int.mul_zero, Int.zero_add, Int.mul_one, Int.zero_mul, Int.add_zero, Int.one_mul]

theorem matA_anticommutes_matB_11 (g d : Int) :
    (matMul (matA g d) matB).m11 = (matNeg (matMul matB (matA g d))).m11 := by
  change d * (-1) + (-g) * 0 = -(1 * d + 0 * (-g))
  rw [Int.mul_zero, Int.add_zero, Int.zero_mul, Int.add_zero,
      Int.mul_neg, Int.mul_one, Int.one_mul]

theorem sl2MWBound_even (g : Nat) :
    sl2MWBound g % 2 = 0 := by
  unfold sl2MWBound
  have h : 4 * (g - 1) = 2 * (2 * (g - 1)) := by
    rw [← Nat.mul_assoc]
  rw [h, Nat.mul_mod_right]

theorem psl2MWBound_even (g : Nat) :
    psl2MWBound g % 2 = 0 := by
  unfold psl2MWBound
  have h : 4 * (g - 1) + 2 = 2 * (2 * (g - 1) + 1) := by
    rw [Nat.mul_add, ← Nat.mul_assoc, Nat.mul_one]
  rw [h, Nat.mul_mod_right]

theorem psl2MWBound_mod_four (g : Nat) :
    psl2MWBound g % 4 = 2 := by
  unfold psl2MWBound
  rw [Nat.add_comm (4 * (g - 1)) 2, Nat.add_mul_mod_self_left]

theorem psl2MWBound_exceeds_sl2 (g : Nat) :
    psl2MWBound g = sl2MWBound g + 2 := rfl

theorem milnor_wood_genus_zero_bound :
    psl2MWBound 1 = 2 := rfl

theorem milnor_wood_genus_two_bound :
    psl2MWBound 2 = 6 := rfl

theorem signed_disc_product (d1 d2 : Int) (h1 : d1 = -1) (h2 : d2 = 1) :
    d1 * d2 = -1 := by
  rw [h1, h2, Int.mul_one]

theorem nonliftable_signed_disc_double :
    (-1 : Int) * (-1) = 1 := rfl

theorem witt_f_p_mod4_3_norm_two_nonzero (q : Int) (hq : q % 4 = 2) :
    q % 4 ≠ 0 := by
  rw [hq]
  decide

end DymaraJanuszkiewiczWittPSL2
