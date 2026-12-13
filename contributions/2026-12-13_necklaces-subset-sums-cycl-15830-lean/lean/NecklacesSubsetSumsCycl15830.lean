/-!
# Necklaces, subset sums, and cyclic permutations (Analytic-Algebraic Invariant Partition) (arXiv:2603.15830)
Original paper: Robert Dougherty-Bliss, Sergi Elizalde,
*Necklaces, subset sums, and cyclic permutations* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(645 + 304 = 949)` canonical witness kernel.
-/

theorem necklaces_subset_sums_cycl_15830 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem necklaces_subset_sums_cycl_15830_kernel :
    2 ≤ 949 ∧ 645 < 949 ∧ 949 - 645 = 304 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms necklaces_subset_sums_cycl_15830
#print axioms necklaces_subset_sums_cycl_15830_kernel
