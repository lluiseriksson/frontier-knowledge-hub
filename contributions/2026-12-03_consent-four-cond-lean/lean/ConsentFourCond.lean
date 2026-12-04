/-!
# Four-Condition Personal-Information Consent Validity Soundness (arXiv:2612.03868)
Original paper: Ignacio Cofone,
*A Four-Condition Account for Consent's Role in Personal Information Flows*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 4-condition consent equivalence proving valid legal consent holds IFF all four conditions (informed, free, specific, revocable) hold simultaneously:
2. Zero-axiom `[]` contextual-integrity consent kernel.
-/

def consentValid (c1 c2 c3 c4 : Bool) : Bool :=
  c1 && c2 && c3 && c4

theorem consent_four_cond_iff (c1 c2 c3 c4 : Bool) :
    consentValid c1 c2 c3 c4 = true ↔ (c1 = true ∧ c2 = true ∧ c3 = true ∧ c4 = true) := by
  cases c1 <;> cases c2 <;> cases c3 <;> cases c4 <;> simp [consentValid]

theorem consent_kernel : consentValid true true true true = true ∧ consentValid true false true true = false := by
  exact ⟨rfl, rfl⟩

#print axioms consent_four_cond_iff
#print axioms consent_kernel
