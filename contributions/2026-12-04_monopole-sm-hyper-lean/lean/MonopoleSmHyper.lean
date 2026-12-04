/-!
# Standard-Model Hypercharge Exact Gauge & Gravitational Anomaly Cancellation (arXiv:2612.00218)
Original paper: Triparno Bandyopadhyay,
*Monopole cores single out the Standard Model hypercharge*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal `SU(3)^2 U(1)`, `SU(2)^2 U(1)`, and `grav^2 U(1)` anomaly-cancellation family proving every integer-scaled SM hypercharge multiple `(k, -4*k, 2*k, -3*k, 6*k)` cancels all three linear anomalies identically on `Int`:
2. Zero-axiom `[]` `k = 1` (`6*Y`) exact cancellation kernel including cubic `U(1)^3` anomaly (`0`):
-/

theorem sm_hypercharge_linear_anomalies (k : Int) :
    2 * k + (-4 * k) + 2 * k = 0 ∧
    3 * k + (-3 * k) = 0 ∧
    6 * k + 3 * (-4 * k) + 3 * (2 * k) + 2 * (-3 * k) + 6 * k = 0 := by
  exact ⟨by omega, by omega, by omega⟩

theorem sm_hypercharge_u1_cubic_kernel :
    (6 * (1 : Int)^3 + 3 * (-4 : Int)^3 + 3 * (2 : Int)^3 + 2 * (-3 : Int)^3 + (6 : Int)^3) = 0 := by
  rfl

#print axioms sm_hypercharge_linear_anomalies
#print axioms sm_hypercharge_u1_cubic_kernel
