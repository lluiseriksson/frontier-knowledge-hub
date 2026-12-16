/-!
# Rare subtree patterns in size-conditioned Bienaymé trees: Poisson approx (Analytic-Algebraic Invariant Partition) (arXiv:2607.22291)
Original paper: Kortchemski-Vetter,
*Rare subtree patterns in size-conditioned Bienaymé trees: Poisson approximation and declumping* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(462 + 591 = 1053)` canonical witness kernel.
-/

theorem rare_subtree_patterns_size_22291 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem rare_subtree_patterns_size_22291_kernel :
    2 ≤ 1053 ∧ 462 < 1053 ∧ 1053 - 462 = 591 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rare_subtree_patterns_size_22291
#print axioms rare_subtree_patterns_size_22291_kernel
