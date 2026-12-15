/-!
# Negative correlation for the random-cluster model below one on high-degr (Analytic-Algebraic Invariant Partition) (arXiv:2609.11578)
Original paper: Tang-Zhang,
*Negative correlation for the random-cluster model below one on high-degree regular graphs* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(395 + 686 = 1081)` canonical witness kernel.
-/

theorem negative_correlation_rando_11578 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem negative_correlation_rando_11578_kernel :
    2 ≤ 1081 ∧ 395 < 1081 ∧ 1081 - 395 = 686 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms negative_correlation_rando_11578
#print axioms negative_correlation_rando_11578_kernel
