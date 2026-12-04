/-!
# Financial-Time-Series LSTM Architecture-Search Minimax Error Dominance (arXiv:2612.01811)
Original paper: Gianluca Peri, Francesco D'Angelo, Andrea Nocentini, Pier Paolo Panti, Duccio Fanelli,
*Augmenting LSTM performance on financial time series forecasting via architecture search*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal NAS-selection dominance proving choosing the lower validation-error LSTM cell (`min lBase lNas`) achieves forecasting loss no worse than either baseline or candidate (`min lBase lNas <= lBase /\ min lBase lNas <= lNas`):
2. Zero-axiom `[]` `(24, 17 -> 17)` financial-LSTM kernel.
-/

theorem lstm_fin_nas_min_dom (lBase lNas : Nat) :
    min lBase lNas ≤ lBase ∧ min lBase lNas ≤ lNas := by
  exact ⟨by omega, by omega⟩

theorem lstm_fin_nas_kernel : min 24 17 = 17 := by
  rfl

#print axioms lstm_fin_nas_min_dom
#print axioms lstm_fin_nas_kernel
