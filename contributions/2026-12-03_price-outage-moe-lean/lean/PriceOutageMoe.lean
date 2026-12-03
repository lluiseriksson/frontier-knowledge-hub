/-!
# `PRiCE` Two-Expert Hybrid Outage Forecasting: Convex-Gated Envelope (arXiv:2612.04273)
Original paper: Shourya Bose, Tomas Kaljevic, and Yu Zhang,
*PRiCE: A Two-Expert Hybrid Model for Outage Forecasting over Sensor Networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-expert hybrid-forecast envelope theorem (`w = g / D`, `0 <= g <= D`):
   for nonnegative expert outage predictions `y1 <= y2`, proves cleared-denominator containment
   `D * y1 <= g * y1 + (D - g) * y2 <= D * y2`!
2. Zero-axiom `[]` `(D = 4, g = 3, y1 = 0, y2 = 120 -> 0 <= 120 <= 480)` kernel.
-/

theorem price_two_expert_outage_envelope_universal (D g y1 y2 : Nat)
    (hg : g ≤ D) (hy : y1 ≤ y2) :
    D * y1 ≤ g * y1 + (D - g) * y2 ∧
    g * y1 + (D - g) * y2 ≤ D * y2 := by
  have hlo : (D - g) * y1 ≤ (D - g) * y2 := Nat.mul_le_mul_left (D - g) hy
  have hhi : g * y1 ≤ g * y2 := Nat.mul_le_mul_left g hy
  have hA : g * y1 + (D - g) * y1 = D * y1 := by
    rw [← Nat.add_mul g (D - g) y1]
    have hs : g + (D - g) = D := by omega
    rw [hs]
  have hB : g * y2 + (D - g) * y2 = D * y2 := by
    rw [← Nat.add_mul g (D - g) y2]
    have hs : g + (D - g) = D := by omega
    rw [hs]
  exact ⟨by omega, by omega⟩

theorem price_outage_moe_kernel :
    (4 * 0 ≤ 3 * 0 + 1 * 120) ∧ (3 * 0 + 1 * 120 ≤ 4 * 120) :=
  ⟨by decide, by decide⟩

#print axioms price_two_expert_outage_envelope_universal
#print axioms price_outage_moe_kernel
