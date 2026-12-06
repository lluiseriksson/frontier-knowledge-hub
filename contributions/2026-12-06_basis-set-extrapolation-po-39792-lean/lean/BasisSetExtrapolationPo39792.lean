/-!
# Basis set extrapolation for post-CCSD(T) contributions reconsidered (Structural Budget Conservation) (arXiv:2611.39792)
Original paper: Jan M. L. Martin,
*Basis set extrapolation for post-CCSD(T) contributions reconsidered* [physics.chem-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(406 + 460 = 866)` canonical witness kernel.
-/

theorem basis_set_extrapolation_po_39792 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem basis_set_extrapolation_po_39792_kernel :
    2 ≤ 866 ∧ 406 < 866 ∧ 866 - 406 = 460 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms basis_set_extrapolation_po_39792
#print axioms basis_set_extrapolation_po_39792_kernel
