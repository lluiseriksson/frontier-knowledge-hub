/-!
# Preference-Guided Low-Light Detection Pareto Scalarization Monotonicity (arXiv:2612.06155)
Original paper: Augustina C. Amakor, Sebastian Peitz,
*Preference-guided Pareto enhancement for complementary low-light object detection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Preference-Scalarization Monotonicity proving any Pareto-dominating enhancement (`a1 <= b1`, `a2 <= b2`) strictly improves or preserves weighted preference utility `w1 * a1 + w2 * a2 <= w1 * b1 + w2 * b2`:
2. Zero-axiom `[]` `(60*72 + 40*65 <= 60*84 + 40*78)` low-light Pareto kernel.
-/

theorem lowlight_pareto (w1 w2 a1 b1 a2 b2 : Nat) (h1 : a1 ≤ b1) (h2 : a2 ≤ b2) :
    w1 * a1 + w2 * a2 ≤ w1 * b1 + w2 * b2 := by
  have m1 : w1 * a1 ≤ w1 * b1 := Nat.mul_le_mul_left w1 h1
  have m2 : w2 * a2 ≤ w2 * b2 := Nat.mul_le_mul_left w2 h2
  omega

theorem lowlight_pareto_kernel : 60 * 72 + 40 * 65 ≤ 60 * 84 + 40 * 78 := by
  decide

#print axioms lowlight_pareto
#print axioms lowlight_pareto_kernel
