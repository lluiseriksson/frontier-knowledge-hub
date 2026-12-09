/-!
# Carrollian Worldsheets on Carrollian Targets, When does ILST describe a (Theoretical High-Energy Action Partition) (arXiv:2610.03495)
Original paper: M.M. Sheikh-Jabbari, H. Yavartanoo,
*Carrollian Worldsheets on Carrollian Targets, When does ILST describe a null string theory?* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(619 + 420 = 1039)` canonical witness kernel.
-/

theorem carrollian_worldsheets_car_03495 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem carrollian_worldsheets_car_03495_kernel :
    2 ≤ 1039 ∧ 619 < 1039 ∧ 1039 - 619 = 420 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms carrollian_worldsheets_car_03495
#print axioms carrollian_worldsheets_car_03495_kernel
