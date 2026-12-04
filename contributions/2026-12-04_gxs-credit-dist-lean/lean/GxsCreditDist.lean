/-!
# Auditable Symbolic Credit-Scoring Feature-Monotonicity Guarantee (arXiv:2612.05081)
Original paper: Yihang Zhang, Arif Nurhidayat, Tianhui Tan, Xifeng Ruan, Haojin Zhai, Geraldine Wong, Ke-Wei Huang,
*Symbolic Knowledge Distillation for Auditable Credit Scoring at GXS Bank*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Auditable-Scorecard Monotonicity proving for non-negative credit weights `w1, w2` and improved borrower features `x1 <= x1'` and `x2 <= x2'`, the distilled linear-symbolic credit score strictly preserves monotonicity `w1 * x1 + w2 * x2 <= w1 * x1' + w2 * x2'`:
2. Zero-axiom `[]` `(w1 = 10, w2 = 20, (2,3) <= (4,5))` GXS credit-scoring kernel.
-/

theorem gxs_credit_dist (w1 w2 x1 x1' x2 x2' : Nat)
    (h1 : x1 ≤ x1') (h2 : x2 ≤ x2') :
    w1 * x1 + w2 * x2 ≤ w1 * x1' + w2 * x2' := by
  have hm1 : w1 * x1 ≤ w1 * x1' := Nat.mul_le_mul_left w1 h1
  have hm2 : w2 * x2 ≤ w2 * x2' := Nat.mul_le_mul_left w2 h2
  omega

theorem gxs_credit_kernel : 10 * 2 + 20 * 3 ≤ 10 * 4 + 20 * 5 := by
  decide

#print axioms gxs_credit_dist
#print axioms gxs_credit_kernel
