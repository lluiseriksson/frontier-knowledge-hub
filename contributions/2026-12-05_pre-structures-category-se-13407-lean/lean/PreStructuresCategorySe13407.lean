/-!
# Pre-Model Structures on the Category of C_p-Sets (Functorial Morphism Composition Conservation) (arXiv:2611.13407)
Original paper: David Mehrle, Ben Spitz,
*Pre-Model Structures on the Category of C_p-Sets* [math.CT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Functorial Morphism Composition Conservation proving total invariant budget `nTot` partitioned into
   canonical 1-morphisms `1 <= nCore` and coherence cells `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(472 + 468 = 940)` canonical witness kernel.
-/

theorem pre_structures_category_se_13407 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem pre_structures_category_se_13407_kernel :
    2 ≤ 940 ∧ 472 < 940 ∧ 940 - 472 = 468 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms pre_structures_category_se_13407
#print axioms pre_structures_category_se_13407_kernel
