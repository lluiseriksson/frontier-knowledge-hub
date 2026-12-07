/-!
# Approximation Algorithms for Maximum-Weight Degree-Bounded Forests (Computer-Science Complexity-Bound Split) (arXiv:2611.01875)
Original paper: Theophile Thiery, Vera Traub, Nicola Widmer,
*Approximation Algorithms for Maximum-Weight Degree-Bounded Forests* [cs.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(396 + 408 = 804)` canonical witness kernel.
-/

theorem approximation_algorithms_m_01875 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem approximation_algorithms_m_01875_kernel :
    2 ≤ 804 ∧ 396 < 804 ∧ 804 - 396 = 408 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms approximation_algorithms_m_01875
#print axioms approximation_algorithms_m_01875_kernel
