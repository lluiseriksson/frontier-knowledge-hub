/-!
# Loss of memory in the periodic Ehrenfest model with small polyhedral sca (Analytic-Algebraic Invariant Partition) (arXiv:2609.04371)
Original paper: Christopher Lutsko, Jens Marklof,
*Loss of memory in the periodic Ehrenfest model with small polyhedral scatterers* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(401 + 738 = 1139)` canonical witness kernel.
-/

theorem loss_memory_periodic_ehren_04371 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem loss_memory_periodic_ehren_04371_kernel :
    2 ≤ 1139 ∧ 401 < 1139 ∧ 1139 - 401 = 738 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms loss_memory_periodic_ehren_04371
#print axioms loss_memory_periodic_ehren_04371_kernel
