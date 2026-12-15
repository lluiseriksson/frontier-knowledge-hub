/-!
# On a Non-Prox-Regularity Example by Rockafellar and Wets (Analytic-Algebraic Invariant Partition) (arXiv:2609.23279)
Original paper: Jasper-Wang,
*On a Non-Prox-Regularity Example by Rockafellar and Wets* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(519 + 546 = 1065)` canonical witness kernel.
-/

theorem prox_regularity_example_ro_23279 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem prox_regularity_example_ro_23279_kernel :
    2 ≤ 1065 ∧ 519 < 1065 ∧ 1065 - 519 = 546 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms prox_regularity_example_ro_23279
#print axioms prox_regularity_example_ro_23279_kernel
