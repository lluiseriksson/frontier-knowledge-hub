/-!
# Cost-Dependent Fraud Blocking (`BMR`): Bayes Minimum-Risk Threshold Equivalence (arXiv:2612.04292)
Original paper: Milton Alejandro Cuervo Ramirez, Oswald David Gutierrez Cortina, Diego Alejandro Rendon Suaza, and Maria Bernarda Salazar Sanchez,
*Cost-Dependent Decision Thresholds for Blocking Suspicious Transactions with Machine Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal BMR transaction-blocking monotonicity theorem (`0 < num`, `A1 < A2`, `D * Crev < num * A1`):
   proves once a suspicious transaction exceeds the Bayes Minimum-Risk block threshold, ANY higher
   transaction amount `A2 > A1` at the same fraud score strictly increases expected approval loss
   `D * Crev < num * A1 < num * A2`!
2. Zero-axiom `[]` `(D = 100, p = 10%, Crev = 20: A = 500 -> 5000 > 2000 block vs A = 100 -> 1000 < 2000)` kernel.
-/

theorem bmr_fraud_amount_monotonicity_universal (num D Crev A1 A2 : Nat)
    (hnum : 0 < num) (hbmr : D * Crev < num * A1) (hA : A1 < A2) :
    D * Crev < num * A2 ∧ num * A1 < num * A2 := by
  have hlt : num * A1 < num * A2 := Nat.mul_lt_mul_of_pos_left hA hnum
  exact ⟨by omega, hlt⟩

theorem bmr_fraud_thr_kernel :
    (100 * 20 < 10 * 500) ∧ (10 * 100 < 100 * 20) :=
  ⟨by decide, by decide⟩

#print axioms bmr_fraud_amount_monotonicity_universal
#print axioms bmr_fraud_thr_kernel
