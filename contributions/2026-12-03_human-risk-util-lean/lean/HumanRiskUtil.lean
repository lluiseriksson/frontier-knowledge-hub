/-!
# Human-Autonomy Team Risk-Sensitivity: Mean-Variance Utility-Penalty Law (arXiv:2612.04188)
Original paper: Mason O. Smith and Wenlong Zhang,
*Beyond Rational Partners: Aligning with Human Risk-Sensitivity in Human-Autonomy Teams*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal risk-sensitive utility theorem (`U = mu - lam * var`, `0 < var`):
   proves risk aversion (`0 < lam`) strictly lowers subjective utility below expected value
   `mu - lam * var < mu`, AND stronger risk aversion (`lam1 < lam2`) strictly lowers utility further!
2. Zero-axiom `[]` `(mu = 100, var = 15: lam = 2 -> U = 70 < 100; lam = 3 -> U = 55 < 70)` kernel.
-/

theorem human_risk_sensitivity_penalty_universal (mu lam1 lam2 var : Int)
    (hvar : 0 < var) (hl1 : 0 < lam1) (hl12 : lam1 < lam2) :
    mu - lam1 * var < mu ∧ mu - lam2 * var < mu - lam1 * var := by
  have hp1 : 0 < lam1 * var := Int.mul_pos hl1 hvar
  have hdiff : 0 < (lam2 - lam1) * var := Int.mul_pos (by omega) hvar
  have hsub : (lam2 - lam1) * var = lam2 * var - lam1 * var := Int.sub_mul lam2 lam1 var
  exact ⟨by omega, by omega⟩

theorem human_risk_util_kernel :
    ((100 - 2 * 15 : Int) < 100) ∧ ((100 - 3 * 15 : Int) < 100 - 2 * 15) :=
  ⟨by decide, by decide⟩

#print axioms human_risk_sensitivity_penalty_universal
#print axioms human_risk_util_kernel
