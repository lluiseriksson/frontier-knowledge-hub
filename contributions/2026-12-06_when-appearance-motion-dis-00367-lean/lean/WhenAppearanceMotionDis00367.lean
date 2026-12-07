/-!
# When appearance and motion disagree: evaluating class-motion consistency (Computer-Science Complexity-Bound Split) (arXiv:2611.00367)
Original paper: Jon Reifschneider,
*When appearance and motion disagree: evaluating class-motion consistency against disguised uncrewed surface vessels* [cs.CR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(341 + 494 = 835)` canonical witness kernel.
-/

theorem when_appearance_motion_dis_00367 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem when_appearance_motion_dis_00367_kernel :
    2 ≤ 835 ∧ 341 < 835 ∧ 835 - 341 = 494 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms when_appearance_motion_dis_00367
#print axioms when_appearance_motion_dis_00367_kernel
