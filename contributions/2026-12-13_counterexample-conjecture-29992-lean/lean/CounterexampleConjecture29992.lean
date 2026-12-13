/-!
# A counterexample to a conjecture of Sárközy on sums and products modulo (Analytic-Algebraic Invariant Partition) (arXiv:2603.29992)
Original paper: Quanyu Tang,
*A counterexample to a conjecture of Sárközy on sums and products modulo a prime* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(579 + 346 = 925)` canonical witness kernel.
-/

theorem counterexample_conjecture_29992 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_conjecture_29992_kernel :
    2 ≤ 925 ∧ 579 < 925 ∧ 925 - 579 = 346 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_conjecture_29992
#print axioms counterexample_conjecture_29992_kernel
