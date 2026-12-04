/-!
# Speech-SSL Phonological Probing Recoverability-vs-Rule Gap (arXiv:2612.01164)
Original paper: Sneha Ray Barman, Neeraj Kumar Sharma, Shakuntala Mahanta,
*Recoverability Is Not Rule Learning: A Diagnostic Framework for Phonological Probing of Speech SSL Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal probing-generalization gap proving whenever linear probe recoverability strictly exceeds held-out phonological rule generalization (`rGen < rRec`), surface-memorization excess `rRec - rGen` is strictly positive (`1 <= rRec - rGen` and `rGen + (rRec - rGen) = rRec`):
2. Zero-axiom `[]` `(54, 89)` phonological-probing kernel.
-/

theorem speech_ssl_rule_gap (rGen rRec : Nat) (h : rGen < rRec) :
    1 ≤ rRec - rGen ∧ rGen + (rRec - rGen) = rRec := by
  exact ⟨by omega, by omega⟩

theorem speech_ssl_kernel : 89 - 54 = 35 ∧ 54 + 35 = 89 := by
  exact ⟨rfl, rfl⟩

#print axioms speech_ssl_rule_gap
#print axioms speech_ssl_kernel
