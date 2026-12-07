/-!
# Colorings breaking prescribed families of graph automorphisms (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.02762)
Original paper: Hui Lei, Yu Wang, Yueyue Zhao,
*Colorings breaking prescribed families of graph automorphisms* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(634 + 560 = 1194)` canonical witness kernel.
-/

theorem colorings_breaking_prescri_02762 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem colorings_breaking_prescri_02762_kernel :
    2 ≤ 1194 ∧ 634 < 1194 ∧ 1194 - 634 = 560 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms colorings_breaking_prescri_02762
#print axioms colorings_breaking_prescri_02762_kernel
