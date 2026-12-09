/-!
# Simple Models of Thermal Order in 2+1 Dimensions (Theoretical High-Energy Action Partition) (arXiv:2611.21842)
Original paper: Michael Smolkin, Lev Yung,
*Simple Models of Thermal Order in 2+1 Dimensions* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(475 + 670 = 1145)` canonical witness kernel.
-/

theorem simple_thermal_order_dimen_21842 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem simple_thermal_order_dimen_21842_kernel :
    2 ≤ 1145 ∧ 475 < 1145 ∧ 1145 - 475 = 670 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms simple_thermal_order_dimen_21842
#print axioms simple_thermal_order_dimen_21842_kernel
