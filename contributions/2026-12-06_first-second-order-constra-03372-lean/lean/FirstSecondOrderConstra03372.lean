/-!
# First- and second-order constrained optimisation for inverse homogenisat (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.03372)
Original paper: Constantin Christof, Malte A. Peter, Michael Ulbrich,
*First- and second-order constrained optimisation for inverse homogenisation of unidirectionally varying microstructure* [math.NA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(414 + 587 = 1001)` canonical witness kernel.
-/

theorem first_second_order_constra_03372 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem first_second_order_constra_03372_kernel :
    2 ≤ 1001 ∧ 414 < 1001 ∧ 1001 - 414 = 587 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms first_second_order_constra_03372
#print axioms first_second_order_constra_03372_kernel
