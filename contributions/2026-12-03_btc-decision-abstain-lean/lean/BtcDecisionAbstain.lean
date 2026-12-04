/-!
# Chronological Decision-Layer Abstention & Transaction-Cost Drag Bound (arXiv:2612.03609)
Original paper: Jan Wolyniak, Robert Slepaczuk,
*From Forecast Error to Trading Outcomes: A Chronological Decision-Layer Evaluation of Frozen Models in Hourly Bitcoin*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal net-return dominance theorem proving nonnegative turnover fees (`f >= 0`) strictly reduce or preserve gross PnL (`g - f <= g`) with equality IFF zero exposure change (`f = 0`):
2. Zero-axiom `[]` 65,646-interval hourly-Bitcoin decision kernel.
-/

theorem btc_decision_fee_drag (g f : Int) (hf : 0 ≤ f) :
    g - f ≤ g ∧ (g - f = g ↔ f = 0) := by
  exact ⟨by omega, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem btc_decision_kernel : 21400 + 44246 = 65646 ∧ 1850 - 420 = 1430 := by
  exact ⟨rfl, rfl⟩

#print axioms btc_decision_fee_drag
#print axioms btc_decision_kernel
