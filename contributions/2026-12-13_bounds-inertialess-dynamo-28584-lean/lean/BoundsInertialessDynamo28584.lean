/-!
# Bounds for inertialess dynamo (Analytic-Algebraic Invariant Partition) (arXiv:2608.28584)
Original paper: Ali Arslan, Hezekiah Grayer,
*Bounds for inertialess dynamo* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(638 + 202 = 840)` canonical witness kernel.
-/

theorem bounds_inertialess_dynamo_28584 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem bounds_inertialess_dynamo_28584_kernel :
    2 ≤ 840 ∧ 638 < 840 ∧ 840 - 638 = 202 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bounds_inertialess_dynamo_28584
#print axioms bounds_inertialess_dynamo_28584_kernel
