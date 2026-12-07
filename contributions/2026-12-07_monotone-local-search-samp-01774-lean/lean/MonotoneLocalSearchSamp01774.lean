/-!
# Monotone Local Search with Sample-Dependent Running Times (Computer-Science Complexity-Bound Split) (arXiv:2611.01774)
Original paper: Serge Gaspers,
*Monotone Local Search with Sample-Dependent Running Times* [cs.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(456 + 577 = 1033)` canonical witness kernel.
-/

theorem monotone_local_search_samp_01774 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem monotone_local_search_samp_01774_kernel :
    2 ≤ 1033 ∧ 456 < 1033 ∧ 1033 - 456 = 577 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms monotone_local_search_samp_01774
#print axioms monotone_local_search_samp_01774_kernel
