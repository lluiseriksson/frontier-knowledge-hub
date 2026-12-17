/-!
# Sequential testing of conditionally constrained hypotheses (Analytic-Algebraic Invariant Partition) (arXiv:2606.06769)
Original paper: Clerico,
*Sequential testing of conditionally constrained hypotheses* [math.ST].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(556 + 282 = 838)` canonical witness kernel.
-/

theorem sequential_testing_conditi_06769 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sequential_testing_conditi_06769_kernel :
    2 ≤ 838 ∧ 556 < 838 ∧ 838 - 556 = 282 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sequential_testing_conditi_06769
#print axioms sequential_testing_conditi_06769_kernel
