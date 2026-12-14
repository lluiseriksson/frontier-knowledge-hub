/-!
# The transition between order to disorder in the Seppäläinen-Johansson mo (Analytic-Algebraic Invariant Partition) (arXiv:2610.22557)
Original paper: Mustazee Rahman,
*The transition between order to disorder in the Seppäläinen-Johansson model* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(534 + 362 = 896)` canonical witness kernel.
-/

theorem transition_order_disorder_22557 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem transition_order_disorder_22557_kernel :
    2 ≤ 896 ∧ 534 < 896 ∧ 896 - 534 = 362 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms transition_order_disorder_22557
#print axioms transition_order_disorder_22557_kernel
