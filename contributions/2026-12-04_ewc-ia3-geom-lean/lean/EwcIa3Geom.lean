/-!
# EWC-IA3 Fisher-Weighted Continual-PEFT Regularization Non-Negativity (arXiv:2612.04849)
Original paper: Xiaoyan Li, Lanpei Li, Massimo Coppola, Vincenzo Lomonaco, Antonio Carta,
*EWC-IA3: Adapter Geometry Determines Forgetting in Continual Parameter-Efficient Fine-Tuning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal EWC-IA3 Quadratic Penalty Non-Negativity proving that for any non-negative Fisher curvature `f >= 0`, regularization weight `lam >= 0`, and signed IA3 adapter displacement `d : Int`, the quadratic penalty `lam * f * (d * d) >= 0`:
2. Zero-axiom `[]` `(lam = 2, f = 10, d = -3)` EWC-IA3 kernel.
-/

private theorem sq_nonneg (a : Int) : 0 ≤ a * a := by
  by_cases h : 0 ≤ a
  · exact Int.mul_nonneg h h
  · have hNeg : 0 ≤ -a := by omega
    have hProd : 0 ≤ (-a) * (-a) := Int.mul_nonneg hNeg hNeg
    simpa [Int.neg_mul, Int.mul_neg, Int.neg_neg] using hProd

theorem ewc_ia3_geom (lam f d : Int) (hL : 0 ≤ lam) (hF : 0 ≤ f) :
    0 ≤ lam * f * (d * d) := by
  have hSq : 0 ≤ d * d := sq_nonneg d
  have hLF : 0 ≤ lam * f := Int.mul_nonneg hL hF
  exact Int.mul_nonneg hLF hSq

theorem ewc_ia3_kernel : (0 : Int) ≤ 2 * 10 * ((-3) * (-3)) := by
  decide

#print axioms ewc_ia3_geom
#print axioms ewc_ia3_kernel
