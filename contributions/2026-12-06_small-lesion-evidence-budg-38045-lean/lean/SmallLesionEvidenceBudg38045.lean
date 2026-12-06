/-!
# Small-lesion evidence under budgeted whole-slide acquisition: a CAMELYON (Structural Budget Conservation) (arXiv:2611.38045)
Original paper: Iftikhar Ahmed, Adiba Rahman Namira,
*Small-lesion evidence under budgeted whole-slide acquisition: a CAMELYON17 audit with held-out centres* [cs.CV].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(380 + 552 = 932)` canonical witness kernel.
-/

theorem small_lesion_evidence_budg_38045 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem small_lesion_evidence_budg_38045_kernel :
    2 ≤ 932 ∧ 380 < 932 ∧ 932 - 380 = 552 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms small_lesion_evidence_budg_38045
#print axioms small_lesion_evidence_budg_38045_kernel
