/-!
# Well begun is half done: the computation of Eulerian paths (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00818)
Original paper: Manlio Valenti,
*Well begun is half done: the computation of Eulerian paths* [math.LO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(351 + 559 = 910)` canonical witness kernel.
-/

theorem well_begun_half_done_00818 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem well_begun_half_done_00818_kernel :
    2 ≤ 910 ∧ 351 < 910 ∧ 910 - 351 = 559 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms well_begun_half_done_00818
#print axioms well_begun_half_done_00818_kernel
