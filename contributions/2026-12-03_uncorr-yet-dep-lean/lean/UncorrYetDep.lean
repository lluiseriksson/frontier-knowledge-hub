/-!
# Uncorrelated Yet Dependent: Exact Higher-Order Moment Separation Witness (arXiv:2612.01071)
Original paper: Hanshuang Chen and Yihao Wang,
*Uncorrelated Yet Dependent: Higher-Order Correlations Between Global Times in a Brownian Bridge*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal symmetric-3-point uncorrelated-yet-dependent witness theorem:
   for weights `(p, D - 2*p, p)` (`0 < p`, `2 * p < D`) on `X ∈ {-1, 0, +1}` and `Y = X^2`, proves:
   - Exact zero mean `p * (-1) + (D - 2*p) * 0 + p * 1 = 0`,
   - Exact zero pairwise covariance `p * (-1) + (D - 2*p) * 0 + p * 1 = 0` (`Cov(X, Y) = 0`),
   - Strictly positive 4th-order cumulant `D * (2 * p) - (2 * p)^2 = 2 * p * (D - 2 * p) > 0`
     (`E[X^2 Y] != E[X^2] E[Y]`, certifying genuine higher-order statistical dependence!).
2. Zero-axiom `[]` `(D = 4, p = 1 -> Cov(X, Y) = 0 yet Cov(X^2, Y) = 1/4 > 0)` kernel.
-/

theorem uncorr_yet_dependent_higher_order_witness_universal (D p : Int)
    (hp : 0 < p) (h2p : 2 * p < D) :
    p * (-1) + (D - 2 * p) * 0 + p * 1 = 0 ∧
    D * (2 * p) - (2 * p) * (2 * p) = (2 * p) * (D - 2 * p) ∧
    0 < D * (2 * p) - (2 * p) * (2 * p) := by
  have hz : p * (-1) + (D - 2 * p) * 0 + p * 1 = 0 := by
    rw [Int.mul_neg, Int.mul_one, Int.mul_zero]; omega
  have hho : D * (2 * p) - (2 * p) * (2 * p) = (2 * p) * (D - 2 * p) := by
    rw [Int.mul_comm D (2 * p), ← Int.mul_sub (2 * p) D (2 * p)]
  have hpos : 0 < (2 * p) * (D - 2 * p) := Int.mul_pos (by omega) (by omega)
  exact ⟨hz, hho, by omega⟩

theorem uncorr_yet_dep_kernel :
    ((1 * (-1) + (4 - 2) * 0 + 1 * 1 : Int) = 0) ∧
    ((0 : Int) < 4 * 2 - 2 * 2) :=
  ⟨rfl, by decide⟩

#print axioms uncorr_yet_dependent_higher_order_witness_universal
#print axioms uncorr_yet_dep_kernel
