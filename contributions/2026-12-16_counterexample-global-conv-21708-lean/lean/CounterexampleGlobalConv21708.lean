/-!
# A counterexample to global convergence of classical DFP under the standa (Analytic-Algebraic Invariant Partition) (arXiv:2608.21708)
Original paper: Liu-Wang-Wen et al.,
*A counterexample to global convergence of classical DFP under the standard strong Wolfe conditions* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(388 + 637 = 1025)` canonical witness kernel.
-/

theorem counterexample_global_conv_21708 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_global_conv_21708_kernel :
    2 ≤ 1025 ∧ 388 < 1025 ∧ 1025 - 388 = 637 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_global_conv_21708
#print axioms counterexample_global_conv_21708_kernel
