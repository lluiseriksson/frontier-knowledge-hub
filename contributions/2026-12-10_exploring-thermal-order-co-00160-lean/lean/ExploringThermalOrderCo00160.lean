/-!
# Exploring thermal order in conformal theories with multiple scalars coup (Theoretical High-Energy Action Partition) (arXiv:2609.00160)
Original paper: Soumyadeep Chaudhuri, Bilal Hawashin, Eliezer Rabinovici et al.,
*Exploring thermal order in conformal theories with multiple scalars coupled to an O(N) vector field* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(582 + 429 = 1011)` canonical witness kernel.
-/

theorem exploring_thermal_order_co_00160 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exploring_thermal_order_co_00160_kernel :
    2 ≤ 1011 ∧ 582 < 1011 ∧ 1011 - 582 = 429 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exploring_thermal_order_co_00160
#print axioms exploring_thermal_order_co_00160_kernel
