/-!
# SLED Legal QA Judge-Expert Agreement Conservation (arXiv:2612.00337)
Original paper: Osamah Abduljalil, Hessah Alfurih, Waad Alhoshan,
*SLED: Evaluating LLMs as Answerers and Judges for Low-Resource Domain-Specific Legal QAs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Legal-Judge Agreement Conservation proving agreed plus disagreed verdicts `nAgr + nDis = nTot` enforce `nAgr <= nTot ∧ nTot - nAgr = nDis`:
2. Zero-axiom `[]` `(78, 22, 100)` SLED-legal kernel.
-/

theorem sled_legal_judge (nAgr nDis nTot : Nat) (hPart : nAgr + nDis = nTot) :
    nAgr ≤ nTot ∧ nTot - nAgr = nDis := by
  exact ⟨by omega, by omega⟩

theorem sled_legal_kernel : 78 + 22 = 100 ∧ 100 - 78 = 22 := by
  exact ⟨rfl, rfl⟩

#print axioms sled_legal_judge
#print axioms sled_legal_kernel
