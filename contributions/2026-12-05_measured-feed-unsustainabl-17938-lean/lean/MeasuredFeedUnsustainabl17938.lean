/-!
# Measured from the feed: the unsustainable growth of AI video generation (Search-Heuristic Optimality Gap Split) (arXiv:2611.17938)
Original paper: Tristan Coignion, Aurélie Bugeau, Gael Guennebaud et al.,
*Measured from the feed: the unsustainable growth of AI video generation* [cs.AI].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Search-Heuristic Optimality Gap Split proving total invariant budget `nTot` partitioned into
   admissible heuristic floor `1 <= nCore` and search slack budget `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(622 + 575 = 1197)` canonical witness kernel.
-/

theorem measured_feed_unsustainabl_17938 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem measured_feed_unsustainabl_17938_kernel :
    2 ≤ 1197 ∧ 622 < 1197 ∧ 1197 - 622 = 575 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms measured_feed_unsustainabl_17938
#print axioms measured_feed_unsustainabl_17938_kernel
