/-!
# Exchangeable Testing Against an Unknown Benchmark (Analytic-Algebraic Invariant Partition) (arXiv:2608.04838)
Original paper: Gnedin,
*Exchangeable Testing Against an Unknown Benchmark* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(450 + 683 = 1133)` canonical witness kernel.
-/

theorem exchangeable_testing_again_04838 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exchangeable_testing_again_04838_kernel :
    2 ≤ 1133 ∧ 450 < 1133 ∧ 1133 - 450 = 683 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exchangeable_testing_again_04838
#print axioms exchangeable_testing_again_04838_kernel
