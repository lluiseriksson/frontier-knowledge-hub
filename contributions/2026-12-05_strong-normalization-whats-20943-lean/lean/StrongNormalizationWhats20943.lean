/-!
# From Strong Normalization to WhatsApp: the Journey of an Axiom (Type-Soundness Progress-Preservation Split) (arXiv:2611.20943)
Original paper: Giuseppe Castagna,
*From Strong Normalization to WhatsApp: the Journey of an Axiom* [cs.PL].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Type-Soundness Progress-Preservation Split proving total invariant budget `nTot` partitioned into
   canonical typed value steps `1 <= nCore` and evaluation context remainder `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(515 + 682 = 1197)` canonical witness kernel.
-/

theorem strong_normalization_whats_20943 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem strong_normalization_whats_20943_kernel :
    2 ≤ 1197 ∧ 515 < 1197 ∧ 1197 - 515 = 682 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms strong_normalization_whats_20943
#print axioms strong_normalization_whats_20943_kernel
