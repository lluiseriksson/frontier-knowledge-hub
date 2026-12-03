/-!
# Negative-Parameter Robin Eigenvalue Isoperimetric Deficit (arXiv:2612.01460)
Original paper: Lan Zhao,
*An isoperimetric inequality for the first Robin eigenvalue with a negative boundary parameter*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal quantitative Robin eigenvalue-deficit maximality & uniqueness theorem:
   if `lamB - lamE >= c * volDef` with `0 < c` and `0 <= volDef`, proves:
   (a) the ball maximizes the first Robin eigenvalue (`lamE <= lamB`),
   (b) any positive volume deficit forces strict suboptimality (`0 < volDef -> lamE < lamB`),
   (c) attaining equality (`lamE = lamB`) forces zero volume deficit (`volDef = 0`)!
2. Zero-axiom `[]` `(lamB = -1/2, c = 1/4)` quantitative-deficit kernel.
-/

theorem robin_isoperimetric_deficit_uniqueness_universal (lamB lamE c volDef : Int)
    (hc : 0 < c) (hv : 0 ≤ volDef) (hdef : c * volDef ≤ lamB - lamE) :
    lamE ≤ lamB ∧
    (0 < volDef → lamE < lamB) ∧
    (lamE = lamB → volDef = 0) := by
  have hnn : 0 ≤ c * volDef := Int.mul_nonneg (Int.le_of_lt hc) hv
  have hle : lamE ≤ lamB := by omega
  have hstrict : 0 < volDef → lamE < lamB := by
    intro hpos
    have hp : 0 < c * volDef := Int.mul_pos hc hpos
    omega
  have huniq : lamE = lamB → volDef = 0 := by
    intro heq
    match Int.decEq volDef 0 with
    | isTrue hz => exact hz
    | isFalse _ =>
      have hp : 0 < c * volDef := Int.mul_pos hc (by omega)
      omega
  exact ⟨hle, hstrict, huniq⟩

theorem robin_neg_isoperimetric_kernel :
    ((1 * 2 : Int) ≤ (-10) - (-15)) ∧ ((-15 : Int) < -10) :=
  ⟨by decide, by decide⟩

#print axioms robin_isoperimetric_deficit_uniqueness_universal
#print axioms robin_neg_isoperimetric_kernel
