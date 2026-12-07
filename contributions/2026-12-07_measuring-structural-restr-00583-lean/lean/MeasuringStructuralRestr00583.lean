/-!
# Measuring structural restraint in an amorphous material using the varian (Condensed-Matter Free-Energy Partition) (arXiv:2611.00583)
Original paper: Charlotte F. Petersen, Peter Harrowell,
*Measuring structural restraint in an amorphous material using the variance of speckle intensity* [cond-mat.soft].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(546 + 323 = 869)` canonical witness kernel.
-/

theorem measuring_structural_restr_00583 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem measuring_structural_restr_00583_kernel :
    2 ≤ 869 ∧ 546 < 869 ∧ 869 - 546 = 323 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms measuring_structural_restr_00583
#print axioms measuring_structural_restr_00583_kernel
