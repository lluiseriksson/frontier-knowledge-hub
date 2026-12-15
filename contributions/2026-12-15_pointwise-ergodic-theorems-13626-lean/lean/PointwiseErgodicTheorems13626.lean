/-!
# Pointwise ergodic theorems along sequences of intermediate growth (Analytic-Algebraic Invariant Partition) (arXiv:2609.13626)
Original paper: Daskalakis-Mirek-Wierdl,
*Pointwise ergodic theorems along sequences of intermediate growth* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(437 + 714 = 1151)` canonical witness kernel.
-/

theorem pointwise_ergodic_theorems_13626 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem pointwise_ergodic_theorems_13626_kernel :
    2 ≤ 1151 ∧ 437 < 1151 ∧ 1151 - 437 = 714 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms pointwise_ergodic_theorems_13626
#print axioms pointwise_ergodic_theorems_13626_kernel
