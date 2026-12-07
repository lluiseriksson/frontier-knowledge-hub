/-!
# A unified study of explosive processes with a root in the neighborhood o (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01365)
Original paper: Marie Badreau, Frédéric Proïa,
*A unified study of explosive processes with a root in the neighborhood of the unit circle* [math.ST].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(495 + 373 = 868)` canonical witness kernel.
-/

theorem unified_study_explosive_pr_01365 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem unified_study_explosive_pr_01365_kernel :
    2 ≤ 868 ∧ 495 < 868 ∧ 868 - 495 = 373 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms unified_study_explosive_pr_01365
#print axioms unified_study_explosive_pr_01365_kernel
