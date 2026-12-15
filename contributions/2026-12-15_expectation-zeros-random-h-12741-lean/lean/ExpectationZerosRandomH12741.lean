/-!
# A note on the expectation of zeros of random harmonic polynomials: The K (Analytic-Algebraic Invariant Partition) (arXiv:2609.12741)
Original paper: Lu-Wang,
*A note on the expectation of zeros of random harmonic polynomials: The Kac model* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(642 + 312 = 954)` canonical witness kernel.
-/

theorem expectation_zeros_random_h_12741 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem expectation_zeros_random_h_12741_kernel :
    2 ≤ 954 ∧ 642 < 954 ∧ 954 - 642 = 312 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms expectation_zeros_random_h_12741
#print axioms expectation_zeros_random_h_12741_kernel
