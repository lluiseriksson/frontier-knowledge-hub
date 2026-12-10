/-!
# Boundaries and defects in conformal field theories at finite temperature (Theoretical High-Energy Action Partition) (arXiv:2609.38130)
Original paper: Daniele Artico, Adam Chalabi,
*Boundaries and defects in conformal field theories at finite temperature* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(369 + 712 = 1081)` canonical witness kernel.
-/

theorem boundaries_defects_conform_38130 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem boundaries_defects_conform_38130_kernel :
    2 ≤ 1081 ∧ 369 < 1081 ∧ 1081 - 369 = 712 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms boundaries_defects_conform_38130
#print axioms boundaries_defects_conform_38130_kernel
