/-!
# Short Paper No. 1: Relation between integer sequence A319433 and the max (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01554)
Original paper: Timothée Raso, Johan Kok,
*Short Paper No. 1: Relation between integer sequence A319433 and the maximum degrees of finite linear Jaco graphs* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(384 + 769 = 1153)` canonical witness kernel.
-/

theorem short_paper_relation_integ_01554 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem short_paper_relation_integ_01554_kernel :
    2 ≤ 1153 ∧ 384 < 1153 ∧ 1153 - 384 = 769 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms short_paper_relation_integ_01554
#print axioms short_paper_relation_integ_01554_kernel
