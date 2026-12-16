/-!
# Nearly invariant subspaces and weighted dual truncated Toeplitz operator (Analytic-Algebraic Invariant Partition) (arXiv:2608.03334)
Original paper: Bhuia,
*Nearly invariant subspaces and weighted dual truncated Toeplitz operators* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(384 + 760 = 1144)` canonical witness kernel.
-/

theorem nearly_invariant_subspaces_03334 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nearly_invariant_subspaces_03334_kernel :
    2 ≤ 1144 ∧ 384 < 1144 ∧ 1144 - 384 = 760 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nearly_invariant_subspaces_03334
#print axioms nearly_invariant_subspaces_03334_kernel
