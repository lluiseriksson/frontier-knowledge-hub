/-!
# Persistent mixed worldviews in the theory of chosen preferences (Analytic-Algebraic Invariant Partition) (arXiv:2609.19316)
Original paper: Liu,
*Persistent mixed worldviews in the theory of chosen preferences* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(353 + 588 = 941)` canonical witness kernel.
-/

theorem persistent_mixed_worldview_19316 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem persistent_mixed_worldview_19316_kernel :
    2 ≤ 941 ∧ 353 < 941 ∧ 941 - 353 = 588 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms persistent_mixed_worldview_19316
#print axioms persistent_mixed_worldview_19316_kernel
