/-!
# In-Space Satellite Servicing Shared-Control Convex Blending Envelope (arXiv:2612.05862)
Original paper: Maximilian Mühlbauer, Michael Panzirsch, Bernhard Brunner, Roberto Lampariello, Benedikt Pleintinger, Thomas Hulin, Freek Stulp, Alin Albu-Schäffer, João Silvério,
*A Shared Control Architecture for In-Space Satellite Servicing*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Shared-Control Authority Safety Envelope proving blending operator command `uH` and autonomy command `uA` with authority weight `alpha <= A` guarantees blended torque stays within `[A * min uH uA, A * max uH uA]`:
2. Zero-axiom `[]` `(100*40 <= 30*40 + 70*80 <= 100*80)` satellite-servicing kernel.
-/

theorem sat_serv_shctrl (alpha A uH uA : Nat) (hA : alpha ≤ A) :
    A * min uH uA ≤ alpha * uH + (A - alpha) * uA ∧
    alpha * uH + (A - alpha) * uA ≤ A * max uH uA := by
  have hL1 : alpha * min uH uA ≤ alpha * uH := Nat.mul_le_mul_left alpha (by omega)
  have hL2 : (A - alpha) * min uH uA ≤ (A - alpha) * uA := Nat.mul_le_mul_left (A - alpha) (by omega)
  have hU1 : alpha * uH ≤ alpha * max uH uA := Nat.mul_le_mul_left alpha (by omega)
  have hU2 : (A - alpha) * uA ≤ (A - alpha) * max uH uA := Nat.mul_le_mul_left (A - alpha) (by omega)
  have hS1 : alpha * min uH uA + (A - alpha) * min uH uA = A * min uH uA := by
    rw [← Nat.add_mul, Nat.add_sub_of_le hA]
  have hS2 : alpha * max uH uA + (A - alpha) * max uH uA = A * max uH uA := by
    rw [← Nat.add_mul, Nat.add_sub_of_le hA]
  exact ⟨by omega, by omega⟩

theorem sat_serv_shctrl_kernel :
    100 * min 40 80 ≤ 30 * 40 + (100 - 30) * 80 ∧
    30 * 40 + (100 - 30) * 80 ≤ 100 * max 40 80 := by
  exact ⟨by decide, by decide⟩

#print axioms sat_serv_shctrl
#print axioms sat_serv_shctrl_kernel
