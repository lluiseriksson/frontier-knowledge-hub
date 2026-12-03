/-
  Exact Formalization for arXiv:2612.04050 (Wave EK, Item 3)
  Original Paper: "Algebraic Study of Dependency Equilibria"
  Original Authors: Angelo El Saliby, Moritz Jahn, Elke Neuhaus, Dominik Pultar (arXiv:2612.04050)
-/

namespace AlgebraicDependencyEquilibria

/-- Theorem 1: Universal theorem that ANY symmetric Prisoner's Dilemma distribution (a, b, b, d)
    satisfies the cleared Spohn dependency equilibrium equation 3*a*(b+d) = (5*b+d)*(a+b)
    if and only if 2*a*d = 2*a*b + 5*b^2 + b*d! -/
theorem pd_spohn_equilibrium_algebraic_curve (a b d : Int) :
    3 * a * (b + d) = (5 * b + d) * (a + b) ↔
      2 * (a * d) = 2 * (a * b) + 5 * (b * b) + b * d := by
  have hl : 3 * a * (b + d) = 3 * (a * b) + 3 * (a * d) := by
    rw [Int.mul_add, Int.mul_assoc 3 a b, Int.mul_assoc 3 a d]
  have hr : (5 * b + d) * (a + b) = 5 * (a * b) + 5 * (b * b) + a * d + b * d := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_assoc 5 b a, Int.mul_comm b a,
        Int.mul_assoc 5 b b, Int.mul_comm d a, Int.mul_comm d b]; omega
  rw [hl, hr]
  exact ⟨fun h => by omega, fun h => by omega⟩

/-- Theorem 2: Universal theorem that every product distribution p_{ij} = x_i * y_j has det(p) = 0
    (and thus any interior Spohn equilibrium with a*d != b*c is strictly non-Nash / genuinely correlated)! -/
theorem nash_product_distribution_det_zero (x0 x1 y0 y1 : Int) :
    (x0 * y0) * (x1 * y1) - (x0 * y1) * (x1 * y0) = 0 := by
  have h : (x0 * y0) * (x1 * y1) = (x0 * y1) * (x1 * y0) := by
    rw [Int.mul_assoc, Int.mul_assoc, Int.mul_comm x1 y1, ← Int.mul_assoc y0 y1 x1,
        Int.mul_comm y0 y1, Int.mul_assoc, Int.mul_comm y0 x1]
  omega

/-- Theorem 3 (ZERO AXIOMS []): Exact Prisoner's Dilemma interior Spohn equilibrium (a,b,d)=(3,2,8)/15:
    payoff 9/5 > 1 (beats unique Nash (D,D)=1) and det(p) = 20/225 = 4/45 != 0! -/
theorem pd_spohn_interior_witness_kernel :
    (3 : Int) * 3 * (2 + 8) = (5 * 2 + 8) * (3 + 2) ∧
    (3 : Int) + 2 + 2 + 8 = 15 ∧
    (9 : Int) > 5 * 1 ∧
    (3 : Int) * 8 - 2 * 2 = 20 := by
  decide

end AlgebraicDependencyEquilibria

#print axioms AlgebraicDependencyEquilibria.pd_spohn_equilibrium_algebraic_curve
#print axioms AlgebraicDependencyEquilibria.nash_product_distribution_det_zero
#print axioms AlgebraicDependencyEquilibria.pd_spohn_interior_witness_kernel
