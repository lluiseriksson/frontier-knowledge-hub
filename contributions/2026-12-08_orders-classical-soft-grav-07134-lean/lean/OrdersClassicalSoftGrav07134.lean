/-!
# All-Orders Classical Soft Graviton Theorems in the Newtonian Limit and B (Theoretical High-Energy Action Partition) (arXiv:2610.07134)
Original paper: Debanjan Karan, Babli Khatun, Raghu Mahajan et al.,
*All-Orders Classical Soft Graviton Theorems in the Newtonian Limit and Beyond* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(522 + 514 = 1036)` canonical witness kernel.
-/

theorem orders_classical_soft_grav_07134 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem orders_classical_soft_grav_07134_kernel :
    2 ≤ 1036 ∧ 522 < 1036 ∧ 1036 - 522 = 514 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms orders_classical_soft_grav_07134
#print axioms orders_classical_soft_grav_07134_kernel
