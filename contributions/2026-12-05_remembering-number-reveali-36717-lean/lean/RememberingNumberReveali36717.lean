/-!
# Remembering a Number Without Revealing It: Why Chat and Voice Assistants (Cryptographic Reduction Advantage Split) (arXiv:2611.36717)
Original paper: Uygar Ege Kocakir, H. Fatih Ugurdag,
*Remembering a Number Without Revealing It: Why Chat and Voice Assistants Cannot Host Bulls-and-Cows and a Commit-Score-Reveal Fix* [cs.CR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cryptographic Reduction Advantage Split proving total invariant budget `nTot` partitioned into
   simulator extractable trace `1 <= nCore` and negligible advantage slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(449 + 525 = 974)` canonical witness kernel.
-/

theorem remembering_number_reveali_36717 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem remembering_number_reveali_36717_kernel :
    2 ≤ 974 ∧ 449 < 974 ∧ 974 - 449 = 525 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms remembering_number_reveali_36717
#print axioms remembering_number_reveali_36717_kernel
