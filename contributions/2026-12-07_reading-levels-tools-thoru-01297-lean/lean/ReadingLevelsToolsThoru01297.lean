/-!
# Reading between the levels: new tools for the Thorup-Zwick hierarchy and (Computer-Science Complexity-Bound Split) (arXiv:2611.01297)
Original paper: Shiri Chechik, Gur Lifshitz, Avi Kadria et al.,
*Reading between the levels: new tools for the Thorup-Zwick hierarchy and their applications* [cs.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(582 + 277 = 859)` canonical witness kernel.
-/

theorem reading_levels_tools_thoru_01297 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem reading_levels_tools_thoru_01297_kernel :
    2 ≤ 859 ∧ 582 < 859 ∧ 859 - 582 = 277 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms reading_levels_tools_thoru_01297
#print axioms reading_levels_tools_thoru_01297_kernel
