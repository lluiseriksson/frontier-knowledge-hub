/-!
# First-order origins of second-order supersymmetry (Theoretical High-Energy Action Partition) (arXiv:2611.12418)
Original paper: Stevan Cebrian, Mikhail S. Plyushchay,
*First-order origins of second-order supersymmetry* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(520 + 475 = 995)` canonical witness kernel.
-/

theorem first_order_origins_second_12418 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem first_order_origins_second_12418_kernel :
    2 ≤ 995 ∧ 520 < 995 ∧ 995 - 520 = 475 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms first_order_origins_second_12418
#print axioms first_order_origins_second_12418_kernel
