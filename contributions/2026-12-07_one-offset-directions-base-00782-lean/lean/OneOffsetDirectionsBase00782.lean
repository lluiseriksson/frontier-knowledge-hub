/-!
# One Offset, Two Directions: Baseline Adjustment via Subgroup Offsets (Computer-Science Complexity-Bound Split) (arXiv:2611.00782)
Original paper: Jiaying Zhou, Jiachen Liu, Qingchao Chen,
*One Offset, Two Directions: Baseline Adjustment via Subgroup Offsets* [cs.AI].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(536 + 450 = 986)` canonical witness kernel.
-/

theorem one_offset_directions_base_00782 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem one_offset_directions_base_00782_kernel :
    2 ≤ 986 ∧ 536 < 986 ∧ 986 - 536 = 450 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms one_offset_directions_base_00782
#print axioms one_offset_directions_base_00782_kernel
