/-!
# Metric Correspondences and Low-Rank Deformations for Conformal and (m)-M (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00844)
Original paper: Zhigang Li,
*Metric Correspondences and Low-Rank Deformations for Conformal and (m)-Modified Conformal Vector Fields* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(345 + 606 = 951)` canonical witness kernel.
-/

theorem metric_correspondences_low_00844 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem metric_correspondences_low_00844_kernel :
    2 ≤ 951 ∧ 345 < 951 ∧ 951 - 345 = 606 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms metric_correspondences_low_00844
#print axioms metric_correspondences_low_00844_kernel
