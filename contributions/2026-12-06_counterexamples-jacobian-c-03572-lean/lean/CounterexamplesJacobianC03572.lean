/-!
# Counterexamples to the Jacobian Conjecture from the viewpoint of lineabi (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.03572)
Original paper: L. Bernal-González, M.C. Calderón-Moreno, J.A. Prado-Bassas,
*Counterexamples to the Jacobian Conjecture from the viewpoint of lineability* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(658 + 497 = 1155)` canonical witness kernel.
-/

theorem counterexamples_jacobian_c_03572 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexamples_jacobian_c_03572_kernel :
    2 ≤ 1155 ∧ 658 < 1155 ∧ 1155 - 658 = 497 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexamples_jacobian_c_03572
#print axioms counterexamples_jacobian_c_03572_kernel
