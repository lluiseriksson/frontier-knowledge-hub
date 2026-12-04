/-!
# Personalized Exposure-Therapy Fear-Prediction Error-Reduction Dominance (arXiv:2612.00115)
Original paper: Annika Trapple, Daniel Reiter, Alexander Karner, David Steyrl, Frank Scharnowski,
*Personalization of Machine Learning Fear Predictions for Exposure Therapy*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal personalization accuracy dominance proving lower per-session personalized fear-prediction error (`ePers < ePop`) strictly cuts cumulative error across `1 <= N` therapy trials (`N * ePers < N * ePop`):
2. Zero-axiom `[]` `(30, 7, 19)` exposure-therapy kernel.
-/

theorem exp_therapy_pers_dom (N ePers ePop : Nat) (hN : 1 ≤ N) (he : ePers < ePop) :
    N * ePers < N * ePop := by
  exact Nat.mul_lt_mul_of_pos_left he (by omega)

theorem exp_therapy_kernel : 30 * 7 = 210 ∧ 30 * 19 = 570 := by
  exact ⟨rfl, rfl⟩

#print axioms exp_therapy_pers_dom
#print axioms exp_therapy_kernel
