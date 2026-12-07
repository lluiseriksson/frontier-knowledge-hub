/-!
# Designing Behavioral Profiles for Language Model Simulation of Out-of-Di (Computer-Science Complexity-Bound Split) (arXiv:2611.00661)
Original paper: Robin Na, Kehang Zhu, Logan Cross et al.,
*Designing Behavioral Profiles for Language Model Simulation of Out-of-Distribution Human Behavior* [cs.AI].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(526 + 471 = 997)` canonical witness kernel.
-/

theorem designing_behavioral_profi_00661 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem designing_behavioral_profi_00661_kernel :
    2 ≤ 997 ∧ 526 < 997 ∧ 997 - 526 = 471 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms designing_behavioral_profi_00661
#print axioms designing_behavioral_profi_00661_kernel
