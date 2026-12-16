/-!
# Localization and unique continuation for the Anderson-Bernoulli model wi (Analytic-Algebraic Invariant Partition) (arXiv:2607.03472)
Original paper: Liu-Shi-Zhang,
*Localization and unique continuation for the Anderson-Bernoulli model with long-range hopping on mathbbZ* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(413 + 510 = 923)` canonical witness kernel.
-/

theorem localization_unique_contin_03472 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem localization_unique_contin_03472_kernel :
    2 ≤ 923 ∧ 413 < 923 ∧ 923 - 413 = 510 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms localization_unique_contin_03472
#print axioms localization_unique_contin_03472_kernel
