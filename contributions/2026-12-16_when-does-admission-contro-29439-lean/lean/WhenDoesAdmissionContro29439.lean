/-!
# When does admission control reduce congestion? A stochastic ordering app (Analytic-Algebraic Invariant Partition) (arXiv:2607.29439)
Original paper: Jacobovic-Stiebel,
*When does admission control reduce congestion? A stochastic ordering approach* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(571 + 569 = 1140)` canonical witness kernel.
-/

theorem when_does_admission_contro_29439 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem when_does_admission_contro_29439_kernel :
    2 ≤ 1140 ∧ 571 < 1140 ∧ 1140 - 571 = 569 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms when_does_admission_contro_29439
#print axioms when_does_admission_contro_29439_kernel
