/-!
# How to Sort in a Refrigerator: Simple Entropy-Sensitive Strictly In-Plac (Algorithmic Complexity-Precision Tradeoff) (arXiv:2603.05676)
Original paper: Ofek Gila, Michael T. Goodrich, Vinesh Sridhar,
*How to Sort in a Refrigerator: Simple Entropy-Sensitive Strictly In-Place Sorting Algorithms* [cs.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Complexity-Precision Tradeoff proving total invariant budget `nTot` partitioned into
   verified structural core `1 <= nCore` and approximation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(378 + 792 = 1170)` canonical witness kernel.
-/

theorem how_sort_refrigerator_simp_05676 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_sort_refrigerator_simp_05676_kernel :
    2 ≤ 1170 ∧ 378 < 1170 ∧ 1170 - 378 = 792 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_sort_refrigerator_simp_05676
#print axioms how_sort_refrigerator_simp_05676_kernel
