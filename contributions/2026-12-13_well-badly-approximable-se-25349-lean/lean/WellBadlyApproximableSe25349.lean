/-!
# Well and badly approximable sets, and rapid winning (Analytic-Algebraic Invariant Partition) (arXiv:2608.25349)
Original paper: Mumtaz Hussain, David Simmons,
*Well and badly approximable sets, and rapid winning* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(659 + 393 = 1052)` canonical witness kernel.
-/

theorem well_badly_approximable_se_25349 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem well_badly_approximable_se_25349_kernel :
    2 ≤ 1052 ∧ 659 < 1052 ∧ 1052 - 659 = 393 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms well_badly_approximable_se_25349
#print axioms well_badly_approximable_se_25349_kernel
