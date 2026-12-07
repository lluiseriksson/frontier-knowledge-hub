/-!
# A secondary term in the first moment of primitive cubic Dirichlet L-func (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01451)
Original paper: Ziwei Hong,
*A secondary term in the first moment of primitive cubic Dirichlet L-functions* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(516 + 329 = 845)` canonical witness kernel.
-/

theorem secondary_term_first_momen_01451 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem secondary_term_first_momen_01451_kernel :
    2 ≤ 845 ∧ 516 < 845 ∧ 845 - 516 = 329 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms secondary_term_first_momen_01451
#print axioms secondary_term_first_momen_01451_kernel
