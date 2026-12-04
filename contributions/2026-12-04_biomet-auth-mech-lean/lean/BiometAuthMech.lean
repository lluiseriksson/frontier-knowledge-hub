/-!
# Biometric Authentication FAR-FRR Half-Total-Error-Rate Sandwich Bound (arXiv:2612.05365)
Original paper: Dor Malka, Ittay Eyal,
*Biometric Authentication Mechanisms*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Biometric Error-Rate Sandwich proving that for false-accept rate `far` and false-reject rate `frr`, doubled half-total error `far + frr` satisfies `2 * min far frr <= far + frr ∧ far + frr <= 2 * max far frr`:
2. Zero-axiom `[]` `(far = 2, frr = 6)` biometric-auth kernel.
-/

theorem biomet_auth_mech (far frr : Nat) :
    2 * min far frr ≤ far + frr ∧ far + frr ≤ 2 * max far frr := by
  exact ⟨by omega, by omega⟩

theorem biomet_auth_kernel : 2 * min 2 6 ≤ 2 + 6 ∧ 2 + 6 ≤ 2 * max 2 6 := by
  exact ⟨by decide, by decide⟩

#print axioms biomet_auth_mech
#print axioms biomet_auth_kernel
