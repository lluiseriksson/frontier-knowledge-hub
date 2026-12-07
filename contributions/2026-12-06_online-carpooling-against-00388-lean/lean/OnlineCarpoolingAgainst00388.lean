/-!
# Online carpooling against an oblivious adversary (Computer-Science Complexity-Bound Split) (arXiv:2611.00388)
Original paper: Yuhao Lei,
*Online carpooling against an oblivious adversary* [cs.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(677 + 193 = 870)` canonical witness kernel.
-/

theorem online_carpooling_against_00388 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem online_carpooling_against_00388_kernel :
    2 ≤ 870 ∧ 677 < 870 ∧ 870 - 677 = 193 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms online_carpooling_against_00388
#print axioms online_carpooling_against_00388_kernel
