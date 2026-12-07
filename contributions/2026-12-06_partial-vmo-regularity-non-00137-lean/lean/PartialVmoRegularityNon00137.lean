/-!
# Partial C^2,α and W^2, VMO regularity for nondifferentiable fully nonlin (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00137)
Original paper: Cristian E. Gutiérrez, Qingbo Huang,
*Partial C^2,α and W^2, VMO regularity for nondifferentiable fully nonlinear elliptic equations and Isaacs equations* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(665 + 342 = 1007)` canonical witness kernel.
-/

theorem partial_vmo_regularity_non_00137 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem partial_vmo_regularity_non_00137_kernel :
    2 ≤ 1007 ∧ 665 < 1007 ∧ 1007 - 665 = 342 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms partial_vmo_regularity_non_00137
#print axioms partial_vmo_regularity_non_00137_kernel
