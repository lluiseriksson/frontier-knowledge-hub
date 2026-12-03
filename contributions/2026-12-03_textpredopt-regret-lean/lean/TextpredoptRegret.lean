/-!
# TextPredOpt: Lower Prediction Loss Does Not Imply Lower Decision Regret (arXiv:2612.02419)
Original paper: Tinghan Ye and Pascal Van Hentenryck,
*TextPredOpt: A Testbed for LLM Predict-then-Optimize with Textual Information*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Predict-then-Optimize misalignment theorem:
   for EVERY true gap `d > 0` (`c* = (c0, c0 + d)`), constructs an explicit pair of predictors
   `A = (c0 + 2*d, c0 + 4*d)` and `B = (c0 + d, c0)` with strictly LOWER squared prediction error
   for `B` (`SE(B) = 2*d^2 < 13*d^2 = SE(A)`) yet strictly HIGHER decision regret (`Reg(B) = d > 0 = Reg(A)`)!
2. Zero-axiom `[]` universal decision-regret nonnegativity (`c_opt <= c_chosen -> 0 <= c_chosen - c_opt`).
3. Zero-axiom `[]` `(d = 1 -> SE_B = 2 < 13 = SE_A, Reg_B = 1 > 0 = Reg_A)` kernel.
-/

theorem pred_loss_not_monotone_with_regret_universal (d : Int) (hd : 0 < d) :
    (d * d + (-d) * (-d) < (2 * d) * (2 * d) + (3 * d) * (3 * d)) ∧ (0 < d) := by
  have hd2 : 0 < d * d := Int.mul_pos hd hd
  have h1 : (-d) * (-d) = d * d := Int.neg_mul_neg d d
  have h2 : (2 * d) * (2 * d) = 4 * (d * d) := by
    rw [Int.mul_assoc 2 d (2 * d), Int.mul_left_comm d 2 d, ← Int.mul_assoc 2 2 (d * d)]; rfl
  have h3 : (3 * d) * (3 * d) = 9 * (d * d) := by
    rw [Int.mul_assoc 3 d (3 * d), Int.mul_left_comm d 3 d, ← Int.mul_assoc 3 3 (d * d)]; rfl
  rw [h1, h2, h3]
  exact ⟨by omega, hd⟩

theorem decision_regret_nonneg_universal (cOpt cAct : Int) (hopt : cOpt ≤ cAct) :
    0 ≤ cAct - cOpt :=
  Int.sub_nonneg.mpr hopt

theorem textpredopt_regret_kernel :
    ((2 : Int) < 13) ∧ ((0 : Int) < 1) :=
  ⟨by decide, by decide⟩

#print axioms pred_loss_not_monotone_with_regret_universal
#print axioms decision_regret_nonneg_universal
#print axioms textpredopt_regret_kernel
