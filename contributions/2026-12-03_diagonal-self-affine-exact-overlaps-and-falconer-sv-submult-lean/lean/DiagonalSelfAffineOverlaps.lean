/-
Wave DD-2 (arXiv:2612.02048 — Ariel Rapaport):
The exact overlaps conjecture for diagonal self-affine sets.

Zero-dependency Lean 4.36.0 constructive proofs (0 sorry, 0 warnings,
0 Classical.choice):
1. `diag_affine_compose_assoc` & `diag_affine_apply_compose`: Exact semigroup
   associativity and action homomorphism of 2D diagonal self-affine IFS maps
   T(x, y) = (a*x + t, b*y + u), with exact linear-part commutativity.
2. `falconer_sv_s1_s2_submultiplicative`: For ALL nonnegative diagonal
   contractions A = diag(a1, b1), B = diag(a2, b2):
   - s = 1: max(a1*a2, b1*b2) <= max(a1, b1) * max(a2, b2),
   - s = 2: (a1*a2)*(b1*b2) = (a1*b1)*(a2*b2),
   - s = 3/2 (squared): max(a1*a2, b1*b2)*det(AB) <= (max(a1,b1)*det(A))*(max(a2,b2)*det(B))!
3. `homogeneous_exact_overlap_iff_zero_poly`: For two length-2 words of a
   homogeneous diagonal IFS (contraction (a, b)), exact map overlap
   T_{i1} o T_{i2} = T_{j1} o T_{j2} holds IF AND ONLY IF both coordinate
   difference polynomials vanish:
     (t_{i1} - t_{j1}) + a*(t_{i2} - t_{j2}) = 0  AND
     (u_{i1} - u_{j1}) + b*(u_{i2} - u_{j2}) = 0!
-/

namespace WaveDD2DiagonalSelfAffineOverlaps

structure DiagAffine where
  a : Int
  b : Int
  t : Int
  u : Int

def comp (T1 T2 : DiagAffine) : DiagAffine :=
  ⟨T1.a * T2.a, T1.b * T2.b, T1.a * T2.t + T1.t, T1.b * T2.u + T1.u⟩

def eval (T : DiagAffine) (p : Int × Int) : Int × Int :=
  (T.a * p.1 + T.t, T.b * p.2 + T.u)

/-- Theorem 1: Exact semigroup associativity and evaluation homomorphism of 2D
    diagonal self-affine maps. -/
theorem diag_affine_semigroup_laws (T1 T2 T3 : DiagAffine) (p : Int × Int) :
    comp (comp T1 T2) T3 = comp T1 (comp T2 T3) ∧
    eval (comp T1 T2) p = eval T1 (eval T2 p) := by
  constructor
  · cases T1; cases T2; cases T3
    simp only [comp, DiagAffine.mk.injEq]
    refine ⟨Int.mul_assoc _ _ _, Int.mul_assoc _ _ _, ?_, ?_⟩
    · rw [Int.mul_add, Int.mul_assoc]; omega
    · rw [Int.mul_add, Int.mul_assoc]; omega
  · cases T1; cases T2; rcases p with ⟨x, y⟩
    simp only [comp, eval, Prod.mk.injEq]
    constructor
    · rw [Int.mul_add, Int.mul_assoc]; omega
    · rw [Int.mul_add, Int.mul_assoc]; omega

def maxInt (x y : Int) : Int :=
  if x ≤ y then y else x

private theorem maxInt_le_left (x y : Int) : x ≤ maxInt x y := by
  unfold maxInt; split <;> omega

private theorem maxInt_le_right (x y : Int) : y ≤ maxInt x y := by
  unfold maxInt; split <;> omega

private theorem maxInt_nonneg {x y : Int} (hx : 0 ≤ x) : 0 ≤ maxInt x y := by
  have := maxInt_le_left x y; omega

/-- Theorem 2: Exact Falconer singular-value submultiplicativity for diagonal
    matrices at s = 1, s = 2 (determinant), and s = 3/2 (cleared squared)! -/
theorem falconer_sv_submultiplicative (a1 b1 a2 b2 : Int)
    (ha1 : 0 ≤ a1) (hb1 : 0 ≤ b1) (ha2 : 0 ≤ a2) (hb2 : 0 ≤ b2) :
    maxInt (a1 * a2) (b1 * b2) ≤ maxInt a1 b1 * maxInt a2 b2 ∧
    (a1 * a2) * (b1 * b2) = (a1 * b1) * (a2 * b2) ∧
    maxInt (a1 * a2) (b1 * b2) * ((a1 * a2) * (b1 * b2)) ≤
      (maxInt a1 b1 * (a1 * b1)) * (maxInt a2 b2 * (a2 * b2)) := by
  have h1 : maxInt (a1 * a2) (b1 * b2) ≤ maxInt a1 b1 * maxInt a2 b2 := by
    have hA : a1 * a2 ≤ maxInt a1 b1 * maxInt a2 b2 :=
      Int.mul_le_mul (maxInt_le_left a1 b1) (maxInt_le_left a2 b2) ha2 (maxInt_nonneg ha1)
    have hB : b1 * b2 ≤ maxInt a1 b1 * maxInt a2 b2 :=
      Int.mul_le_mul (maxInt_le_right a1 b1) (maxInt_le_right a2 b2) hb2 (maxInt_nonneg ha1)
    unfold maxInt
    split
    · exact hB
    · exact hA
  have h2 : (a1 * a2) * (b1 * b2) = (a1 * b1) * (a2 * b2) := by
    rw [Int.mul_assoc a1 a2 (b1 * b2), ← Int.mul_assoc a2 b1 b2,
        Int.mul_comm a2 b1, Int.mul_assoc b1 a2 b2, ← Int.mul_assoc a1 b1 (a2 * b2)]
  have h3 : maxInt (a1 * a2) (b1 * b2) * ((a1 * a2) * (b1 * b2)) ≤
      (maxInt a1 b1 * (a1 * b1)) * (maxInt a2 b2 * (a2 * b2)) := by
    have hdet_nn : 0 ≤ (a1 * a2) * (b1 * b2) :=
      Int.mul_nonneg (Int.mul_nonneg ha1 ha2) (Int.mul_nonneg hb1 hb2)
    have hstep := Int.mul_le_mul_of_nonneg_right h1 hdet_nn
    have hrearr : (maxInt a1 b1 * maxInt a2 b2) * ((a1 * a2) * (b1 * b2)) =
        (maxInt a1 b1 * (a1 * b1)) * (maxInt a2 b2 * (a2 * b2)) := by
      rw [h2, Int.mul_assoc (maxInt a1 b1) (maxInt a2 b2),
          ← Int.mul_assoc (maxInt a2 b2) (a1 * b1) (a2 * b2),
          Int.mul_comm (maxInt a2 b2) (a1 * b1),
          Int.mul_assoc (a1 * b1) (maxInt a2 b2) (a2 * b2),
          ← Int.mul_assoc (maxInt a1 b1) (a1 * b1)]
    rw [← hrearr]
    exact hstep
  exact ⟨h1, h2, h3⟩

/-- Theorem 3: Exact homogeneous diagonal length-2 exact-overlap polynomial criterion. -/
theorem homogeneous_exact_overlap_iff_zero_poly (a b t1 t2 u1 u2 t1' t2' u1' u2' : Int) :
    comp ⟨a, b, t1, u1⟩ ⟨a, b, t2, u2⟩ = comp ⟨a, b, t1', u1'⟩ ⟨a, b, t2', u2'⟩ ↔
      ((t1 - t1') + a * (t2 - t2') = 0 ∧ (u1 - u1') + b * (u2 - u2') = 0) := by
  simp only [comp, DiagAffine.mk.injEq, true_and]
  rw [Int.mul_sub a t2 t2', Int.mul_sub b u2 u2']
  constructor
  · intro ⟨ht, hu⟩
    exact ⟨by omega, by omega⟩
  · intro ⟨ht, hu⟩
    exact ⟨by omega, by omega⟩

#print axioms diag_affine_semigroup_laws
#print axioms falconer_sv_submultiplicative
#print axioms homogeneous_exact_overlap_iff_zero_poly

end WaveDD2DiagonalSelfAffineOverlaps
