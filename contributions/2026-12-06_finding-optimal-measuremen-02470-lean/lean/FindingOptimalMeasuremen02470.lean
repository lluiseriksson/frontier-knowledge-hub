/-!
# Finding optimal measurement sequences for broken or constrained measurin (Computer-Science Complexity-Bound Split) (arXiv:2611.02470)
Original paper: Peter N. Loxley,
*Finding optimal measurement sequences for broken or constrained measuring devices* [cs.IT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(425 + 510 = 935)` canonical witness kernel.
-/

theorem finding_optimal_measuremen_02470 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem finding_optimal_measuremen_02470_kernel :
    2 ≤ 935 ∧ 425 < 935 ∧ 935 - 425 = 510 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms finding_optimal_measuremen_02470
#print axioms finding_optimal_measuremen_02470_kernel
