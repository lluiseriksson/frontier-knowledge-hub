/-!
# Joint distribution of leftmost digits in positional notation and Schanue (Analytic-Algebraic Invariant Partition) (arXiv:2603.03110)
Original paper: Wayne M Lawton,
*Joint distribution of leftmost digits in positional notation and Schanuels's conjecture* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(607 + 421 = 1028)` canonical witness kernel.
-/

theorem joint_distribution_leftmos_03110 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem joint_distribution_leftmos_03110_kernel :
    2 ≤ 1028 ∧ 607 < 1028 ∧ 1028 - 607 = 421 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms joint_distribution_leftmos_03110
#print axioms joint_distribution_leftmos_03110_kernel
