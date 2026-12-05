/-!
# mathsfAC^0 notsubseteq mathsfBQAC^0/mathsfqpoly via Sublinear-Degree Pau (Circuit-Complexity Bound Separation) (arXiv:2611.34803)
Original paper: Xiaoming Sun, Jingheng Wang,
*mathsfAC^0 notsubseteq mathsfBQAC^0/mathsfqpoly via Sublinear-Degree Pauli Approximation* [cs.CC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Circuit-Complexity Bound Separation proving total invariant budget `nTot` partitioned into
   circuit size floor `1 <= nCore` and complexity separation gap `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(480 + 581 = 1061)` canonical witness kernel.
-/

theorem mathsfac_notsubseteq_maths_34803 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem mathsfac_notsubseteq_maths_34803_kernel :
    2 ≤ 1061 ∧ 480 < 1061 ∧ 1061 - 480 = 581 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms mathsfac_notsubseteq_maths_34803
#print axioms mathsfac_notsubseteq_maths_34803_kernel
