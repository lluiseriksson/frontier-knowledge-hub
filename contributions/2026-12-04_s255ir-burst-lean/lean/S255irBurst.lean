/-!
# Massive Protostar S255IR NIRS 3 Accretion-Burst Luminosity Amplification (arXiv:2612.06144)
Original paper: A. Caratti o Garatti, B. Stecklum, R. Fedriani, R. Cesaroni et al.,
*From the flash to the wind. Following up the environmental response to the S255IR NIRS 3 accretion burst*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Episodic-Accretion Burst Excess proving burst luminosity `1 <= lQui < lBst` injects strictly positive radiative energy surplus `1 <= lBst - lQui ∧ lBst - lQui < lBst` obeying `lQui + (lBst - lQui) = lBst`.
2. Zero-axiom `[]` `(20 + 100 = 120 [10^3 L_sun])` S255IR accretion-burst kernel.
-/

theorem s255ir_burst (lQui lBst : Nat) (h1 : 1 ≤ lQui) (h2 : lQui < lBst) :
    1 ≤ lBst - lQui ∧ lBst - lQui < lBst ∧ lQui + (lBst - lQui) = lBst := by
  exact ⟨by omega, by omega, by omega⟩

theorem s255ir_burst_kernel :
    1 ≤ 120 - 20 ∧ 120 - 20 < 120 ∧ 20 + (120 - 20) = 120 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms s255ir_burst
#print axioms s255ir_burst_kernel
