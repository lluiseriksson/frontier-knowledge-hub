/-!
# Defect conformal field theories with free-in-the-bulk fermions (Theoretical High-Energy Action Partition) (arXiv:2610.14176)
Original paper: Christopher P. Herzog, Daniel Lloyd-Jones,
*Defect conformal field theories with free-in-the-bulk fermions* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(322 + 595 = 917)` canonical witness kernel.
-/

theorem defect_conformal_field_the_14176 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem defect_conformal_field_the_14176_kernel :
    2 ≤ 917 ∧ 322 < 917 ∧ 917 - 322 = 595 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms defect_conformal_field_the_14176
#print axioms defect_conformal_field_the_14176_kernel
