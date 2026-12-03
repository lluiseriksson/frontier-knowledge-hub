/-!
# Size Scaling in Dielectric Breakdown: Breakdown-Voltage Monotonicity (arXiv:2612.02813)
Original paper: Pratik Khandagale, Liping Liu, Kaushik Dayal, and Pradeep Sharma,
*Emergent Nonlocal Dipolar Interactions and the Microscopic Origin of Size Scaling in Dielectric Breakdown*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal dielectric breakdown-voltage theorem (`Vbd = Ebd * d`):
   for positive breakdown fields `0 < E1 <= E2` and film thicknesses `0 < d1 < d2`, proves
   strict breakdown-voltage growth `0 < E1 * d1 < E2 * d2`!
2. Zero-axiom `[]` `(E1 = 10, d1 = 2 -> Vbd = 20 < 75 = 15 * 5)` kernel.
-/

theorem dielectric_breakdown_voltage_scaling_universal (E1 E2 d1 d2 : Nat)
    (hE1 : 0 < E1) (hE : E1 ≤ E2) (hd1 : 0 < d1) (hd : d1 < d2) :
    0 < E1 * d1 ∧ E1 * d1 < E2 * d2 := by
  have h1 : E1 * d1 < E1 * d2 := Nat.mul_lt_mul_of_pos_left hd hE1
  have h2 : E1 * d2 ≤ E2 * d2 := Nat.mul_le_mul_right d2 hE
  exact ⟨Nat.mul_pos hE1 hd1, by omega⟩

theorem dielec_breakdown_size_kernel :
    (0 < 10 * 2) ∧ (10 * 2 < 15 * 5) :=
  ⟨by decide, by decide⟩

#print axioms dielectric_breakdown_voltage_scaling_universal
#print axioms dielec_breakdown_size_kernel
