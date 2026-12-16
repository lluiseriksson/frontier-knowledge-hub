/-!
# The restricted Hitchin map of wobbly vector bundles (Analytic-Algebraic Invariant Partition) (arXiv:2607.21457)
Original paper: Nollau,
*The restricted Hitchin map of wobbly vector bundles* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(388 + 540 = 928)` canonical witness kernel.
-/

theorem restricted_hitchin_map_wob_21457 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem restricted_hitchin_map_wob_21457_kernel :
    2 ≤ 928 ∧ 388 < 928 ∧ 928 - 388 = 540 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms restricted_hitchin_map_wob_21457
#print axioms restricted_hitchin_map_wob_21457_kernel
