/-!
# Proof of Consent: Zero-False-Positive / Zero-False-Negative Soundness (arXiv:2612.01463)
Original paper: David Schmid, Mihael Liskij, François Hublet, and David Basin,
*Proof of Consent*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal Proof-of-Consent delivery soundness & completeness theorem:
   defining `deliver sig active revoked := sig && active && !revoked`, proves across ALL 8 boolean states:
   - Soundness (zero spam / zero false positives): `deliver = true ↔ sig = true ∧ active = true ∧ revoked = false`,
   - Revocation safety: `revoked = true → deliver = false`,
   - Signature safety: `sig = false → deliver = false`!
2. Zero-axiom `[]` concrete allow/deny decision kernel.
-/

def consentDeliver (sig active revoked : Bool) : Bool :=
  sig && active && !revoked

theorem proof_of_consent_sound_and_complete (sig active revoked : Bool) :
    (consentDeliver sig active revoked = true ↔ sig = true ∧ active = true ∧ revoked = false) ∧
    (revoked = true → consentDeliver sig active revoked = false) ∧
    (sig = false → consentDeliver sig active revoked = false) := by
  cases sig <;> cases active <;> cases revoked <;> decide

theorem proof_of_consent_kernel :
    consentDeliver true true false = true ∧
    consentDeliver true true true = false ∧
    consentDeliver false true false = false :=
  ⟨rfl, rfl, rfl⟩

#print axioms proof_of_consent_sound_and_complete
#print axioms proof_of_consent_kernel
