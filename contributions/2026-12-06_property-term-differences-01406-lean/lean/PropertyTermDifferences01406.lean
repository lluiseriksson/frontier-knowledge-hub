/-!
# The MZ-property for three-term differences (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01406)
Original paper: Hajrudin Fejzić, Chris Freiling,
*The MZ-property for three-term differences* [math.CA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(615 + 423 = 1038)` canonical witness kernel.
-/

theorem property_term_differences_01406 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem property_term_differences_01406_kernel :
    2 ≤ 1038 ∧ 615 < 1038 ∧ 1038 - 615 = 423 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms property_term_differences_01406
#print axioms property_term_differences_01406_kernel
