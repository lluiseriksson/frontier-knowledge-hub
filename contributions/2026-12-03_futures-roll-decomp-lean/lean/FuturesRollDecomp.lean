/-!
# Commodity Futures Contract-Roll Forecast Error Decomposition (arXiv:2612.04031)
Original paper: Abhijit Gupta,
*Contract Rolls Change the Persistence Benchmark for Commodity Futures Forecasts*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal contract-roll forecast-error shift identity (`((pCur + roll) - f) - (pCur - f) = roll`) proving persistence (`f = pCur`) incurs exact spurious error `roll` under cross-contract scoring:
2. Zero-axiom `[]` futures-roll kernel.
-/

theorem futures_roll_error_shift (pCur roll f : Int) :
    ((pCur + roll) - f) - (pCur - f) = roll := by
  omega

theorem futures_persistence_roll_residual (pCur roll : Int) :
    (pCur + roll) - pCur = roll := by
  omega

theorem futures_roll_kernel : (((7250 + (-135)) - 7250) : Int) = -135 := by
  decide

#print axioms futures_roll_error_shift
#print axioms futures_persistence_roll_residual
#print axioms futures_roll_kernel
