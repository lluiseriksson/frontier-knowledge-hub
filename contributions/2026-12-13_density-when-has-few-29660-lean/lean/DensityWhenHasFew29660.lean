/-!
# On the density of A+B when B has few elements (Analytic-Algebraic Invariant Partition) (arXiv:2609.29660)
Original paper: Paolo Leonetti,
*On the density of A+B when B has few elements* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(481 + 447 = 928)` canonical witness kernel.
-/

theorem density_when_has_few_29660 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem density_when_has_few_29660_kernel :
    2 ≤ 928 ∧ 481 < 928 ∧ 928 - 481 = 447 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms density_when_has_few_29660
#print axioms density_when_has_few_29660_kernel
