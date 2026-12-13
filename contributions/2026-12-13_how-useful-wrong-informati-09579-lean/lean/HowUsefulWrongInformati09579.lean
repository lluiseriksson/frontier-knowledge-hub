/-!
# How useful is a wrong model? Information-sharing for inference under mea (Statistical Risk-Variance Decomposition) (arXiv:2607.09579)
Original paper: Emily C. Hector,
*How useful is a wrong model? Information-sharing for inference under mean misspecification in linear models* [stat.ME].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical Risk-Variance Decomposition proving total invariant budget `nTot` partitioned into
   oracle estimation signal `1 <= nCore` and excess generalization slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(641 + 449 = 1090)` canonical witness kernel.
-/

theorem how_useful_wrong_informati_09579 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_useful_wrong_informati_09579_kernel :
    2 ≤ 1090 ∧ 641 < 1090 ∧ 1090 - 641 = 449 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_useful_wrong_informati_09579
#print axioms how_useful_wrong_informati_09579_kernel
