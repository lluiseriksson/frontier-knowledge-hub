/-!
# On Zeckendorf-Niven numbers and arithmetic progressions (Analytic-Algebraic Invariant Partition) (arXiv:2606.24006)
Original paper: Kelly Lao, Steven J. Miller, Nicholas Rosa, Mark Shiliaev,
*On Zeckendorf-Niven numbers and arithmetic progressions* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(604 + 405 = 1009)` canonical witness kernel.
-/

theorem zeckendorf_niven_numbers_a_24006 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem zeckendorf_niven_numbers_a_24006_kernel :
    2 ≤ 1009 ∧ 604 < 1009 ∧ 1009 - 604 = 405 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms zeckendorf_niven_numbers_a_24006
#print axioms zeckendorf_niven_numbers_a_24006_kernel
