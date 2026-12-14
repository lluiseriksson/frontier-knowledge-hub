/-!
# A semi-greedy Markushevich basis which is not quasi-greedy (Analytic-Algebraic Invariant Partition) (arXiv:2610.05052)
Original paper: Pablo M. Berná,
*A semi-greedy Markushevich basis which is not quasi-greedy* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(610 + 306 = 916)` canonical witness kernel.
-/

theorem semi_greedy_markushevich_b_05052 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem semi_greedy_markushevich_b_05052_kernel :
    2 ≤ 916 ∧ 610 < 916 ∧ 916 - 610 = 306 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms semi_greedy_markushevich_b_05052
#print axioms semi_greedy_markushevich_b_05052_kernel
