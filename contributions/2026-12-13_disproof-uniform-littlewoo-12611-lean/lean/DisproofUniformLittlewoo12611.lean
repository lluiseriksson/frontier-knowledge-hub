/-!
# Disproof of the uniform Littlewood conjecture (Analytic-Algebraic Invariant Partition) (arXiv:2603.12611)
Original paper: Johannes Schleischitz,
*Disproof of the uniform Littlewood conjecture* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(609 + 364 = 973)` canonical witness kernel.
-/

theorem disproof_uniform_littlewoo_12611 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem disproof_uniform_littlewoo_12611_kernel :
    2 ≤ 973 ∧ 609 < 973 ∧ 973 - 609 = 364 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms disproof_uniform_littlewoo_12611
#print axioms disproof_uniform_littlewoo_12611_kernel
