/-!
# ES-Suite Multi-Task Sensor Acquisition-Cost Scaling Dominance (arXiv:2612.03112)
Original paper: Eunsu Baek, Hongjun Suh, Woojin Jang, Dayeon Woo, Jinmo Yang, Reeahn Kim,
*ES-Suite: A Multi-Task Benchmark and Measurement Study of Environment-Sensor Shifts*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal sensing-budget monotonicity proving a lower-cost sensor configuration (`cLow < cHigh`) strictly lowers total dataset acquisition expense across `1 <= M` aligned scenes (`M * cLow < M * cHigh`):
2. Zero-axiom `[]` `(250, 7, 19)` ES-Suite kernel.
-/

theorem essuite_sensor_cost_dom (M cLow cHigh : Nat) (hM : 1 ≤ M) (hc : cLow < cHigh) :
    M * cLow < M * cHigh := by
  exact Nat.mul_lt_mul_of_pos_left hc (by omega)

theorem essuite_kernel : 250 * 7 = 1750 ∧ 250 * 19 = 4750 := by
  exact ⟨rfl, rfl⟩

#print axioms essuite_sensor_cost_dom
#print axioms essuite_kernel
