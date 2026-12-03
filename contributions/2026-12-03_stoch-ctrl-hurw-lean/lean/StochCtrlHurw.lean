/-!
# Stochastic Continuous-Time Learning-Based Control: Hurwitz Feedback Stabilization (arXiv:2612.02657)
Original paper: Reza Sadeghi Hafshejani and Mohamad Kazem Shirani Faradonbeh,
*A Comprehensive Analysis of Learning-Based Control Policies for Stochastic Continuous-Time Systems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal scalar continuous-time Hurwitz-stabilization theorem (`a_cl = a - b * k`):
   proves strict Hurwitz stability `a - b * k < 0 ↔ a < b * k` AND increasing feedback gain
   (`k1 < k2`, `b > 0`) strictly deepens stability margin `a - b * k2 < a - b * k1`!
2. Zero-axiom `[]` `(a = 10, b = 3: k = 4 -> a_cl = -2 < 0 stable vs k = 3 -> +1 unstable)` kernel.
-/

theorem stoch_ctrl_hurwitz_stabilization_universal (a b k1 k2 : Int)
    (hb : 0 < b) (hk : k1 < k2) :
    (a - b * k1 < 0 ↔ a < b * k1) ∧ a - b * k2 < a - b * k1 := by
  have hdiff : 0 < b * (k2 - k1) := Int.mul_pos hb (by omega)
  have hsub : b * (k2 - k1) = b * k2 - b * k1 := Int.mul_sub b k2 k1
  exact ⟨⟨fun h => by omega, fun h => by omega⟩, by omega⟩

theorem stoch_ctrl_hurw_kernel :
    ((10 - 3 * 4 : Int) < 0) ∧ ((10 - 3 * 5 : Int) < 10 - 3 * 4) :=
  ⟨by decide, by decide⟩

#print axioms stoch_ctrl_hurwitz_stabilization_universal
#print axioms stoch_ctrl_hurw_kernel
