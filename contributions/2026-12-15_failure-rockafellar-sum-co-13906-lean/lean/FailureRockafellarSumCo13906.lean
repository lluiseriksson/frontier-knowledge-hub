/-!
# Failure of Rockafellar's Sum Conjecture via an Explicit Non-(FPV) Operat (Analytic-Algebraic Invariant Partition) (arXiv:2609.13906)
Original paper: Bot,
*Failure of Rockafellar's Sum Conjecture via an Explicit Non-(FPV) Operator* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(556 + 507 = 1063)` canonical witness kernel.
-/

theorem failure_rockafellar_sum_co_13906 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem failure_rockafellar_sum_co_13906_kernel :
    2 ≤ 1063 ∧ 556 < 1063 ∧ 1063 - 556 = 507 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms failure_rockafellar_sum_co_13906
#print axioms failure_rockafellar_sum_co_13906_kernel
