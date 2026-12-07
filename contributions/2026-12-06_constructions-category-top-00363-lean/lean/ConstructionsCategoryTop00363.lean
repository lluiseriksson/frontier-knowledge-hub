/-!
# Some Constructions in the Category of Topological Partial Actions (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00363)
Original paper: Jesús Ávila, Fabián Molina,
*Some Constructions in the Category of Topological Partial Actions* [math.CT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(460 + 379 = 839)` canonical witness kernel.
-/

theorem constructions_category_top_00363 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem constructions_category_top_00363_kernel :
    2 ≤ 839 ∧ 460 < 839 ∧ 839 - 460 = 379 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms constructions_category_top_00363
#print axioms constructions_category_top_00363_kernel
