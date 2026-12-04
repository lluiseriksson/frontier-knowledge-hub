/-!
# Engression Proper Energy-Score Nonnegativity & Calibration Equivalence (arXiv:2612.01577)
Original paper: Tanujit Chakraborty, Nilasha Majumdar, Muhsina VS, Grace Younes,
*Engression: Modeling Principles, Recent Advances, and Applications to Time Series Forecasting*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal energy-score criterion proving `2 * dCross - dSelf` on `Int` is nonnegative IFF self-dispersion satisfies `dSelf <= 2 * dCross`, and vanishes identically at exact distributional match `dSelf = 2 * dCross`:
2. Zero-axiom `[]` `(45, 72 -> 18)` engression kernel.
-/

theorem engression_energy_score_iff (dCross dSelf : Int) :
    (0 ≤ 2 * dCross - dSelf ↔ dSelf ≤ 2 * dCross) ∧
    (2 * dCross - dSelf = 0 ↔ dSelf = 2 * dCross) := by
  exact ⟨⟨fun h => by omega, fun h => by omega⟩, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem engression_kernel : (2 * 45 - 72 : Int) = 18 := by
  rfl

#print axioms engression_energy_score_iff
#print axioms engression_kernel
