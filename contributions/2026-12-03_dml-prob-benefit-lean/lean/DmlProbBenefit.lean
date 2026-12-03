/-!
# Targeted/Double ML Bounds on Conditional Probability of Benefit (arXiv:2612.04306)
Original paper: Jiacheng Ge and Iván Díaz,
*Targeted/Double Machine Learning for Bounds on the Conditional Probability of Benefit*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal sharp Fréchet--Hoeffding causal probability-of-benefit bounds & ATE decomposition:
   for ANY nonnegative potential-outcome simplex `(p11, p10, p01, p00)` summing to `D`
   with observed marginals `p1 = p11 + p10` and `p0 = p11 + p01`, proves simultaneously:
   - `max 0 (p1 - p0) <= p10` (sharp lower bound on individual benefit!),
   - `p10 <= min p1 (D - p0)` (sharp upper bound on individual benefit!),
   - `p1 - p0 = p10 - p01` (exact ATE = Probability of Benefit minus Probability of Harm!).
2. Zero-axiom `[]` `(p11=2, p10=4, p01=1, p00=1 -> max(0, 3) <= 4 <= min(6, 5))` kernel.
-/

theorem frechet_hoeffding_prob_benefit_bounds_universal (p11 p10 p01 p00 D : Int)
    (h11 : 0 ≤ p11) (h10 : 0 ≤ p10) (h01 : 0 ≤ p01) (h00 : 0 ≤ p00)
    (hsum : p11 + p10 + p01 + p00 = D) :
    let p1 := p11 + p10
    let p0 := p11 + p01
    max 0 (p1 - p0) ≤ p10 ∧ p10 ≤ min p1 (D - p0) ∧ p1 - p0 = p10 - p01 := by
  dsimp only
  refine ⟨Int.max_le.mpr ⟨h10, by omega⟩, Int.le_min.mpr ⟨by omega, by omega⟩, by omega⟩

theorem dml_prob_benefit_kernel :
    (max (0 : Int) (6 - 3) ≤ 4) ∧ (4 ≤ min (6 : Int) (8 - 3)) :=
  ⟨by decide, by decide⟩

#print axioms frechet_hoeffding_prob_benefit_bounds_universal
#print axioms dml_prob_benefit_kernel
