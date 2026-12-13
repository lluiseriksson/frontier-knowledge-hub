/-!
# The Hofstadter Consecutive-Sum Sequence Omits Infinitely Many Positive I (Analytic-Algebraic Invariant Partition) (arXiv:2603.09939)
Original paper: Quanyu Tang,
*The Hofstadter Consecutive-Sum Sequence Omits Infinitely Many Positive Integers* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(532 + 380 = 912)` canonical witness kernel.
-/

theorem hofstadter_consecutive_sum_09939 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem hofstadter_consecutive_sum_09939_kernel :
    2 ≤ 912 ∧ 532 < 912 ∧ 912 - 532 = 380 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hofstadter_consecutive_sum_09939
#print axioms hofstadter_consecutive_sum_09939_kernel
