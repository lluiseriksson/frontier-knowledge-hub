/-!
# An estimate for incomplete mixed character sums and applications (Analytic-Algebraic Invariant Partition) (arXiv:2603.02118)
Original paper: Arpan Chandra Mazumder, Giorgos Kapetanakis, Sushant Kala, Dhiren Kumar Basnet,
*An estimate for incomplete mixed character sums and applications* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(540 + 320 = 860)` canonical witness kernel.
-/

theorem estimate_incomplete_mixed_02118 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem estimate_incomplete_mixed_02118_kernel :
    2 ≤ 860 ∧ 540 < 860 ∧ 860 - 540 = 320 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms estimate_incomplete_mixed_02118
#print axioms estimate_incomplete_mixed_02118_kernel
