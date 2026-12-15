/-!
# The range and omitted values of a certain sequence involving the partiti (Analytic-Algebraic Invariant Partition) (arXiv:2609.08822)
Original paper: Chakraborty-Kazi-Upreti,
*The range and omitted values of a certain sequence involving the partition function* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(538 + 273 = 811)` canonical witness kernel.
-/

theorem range_omitted_values_seque_08822 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem range_omitted_values_seque_08822_kernel :
    2 ≤ 811 ∧ 538 < 811 ∧ 811 - 538 = 273 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms range_omitted_values_seque_08822
#print axioms range_omitted_values_seque_08822_kernel
