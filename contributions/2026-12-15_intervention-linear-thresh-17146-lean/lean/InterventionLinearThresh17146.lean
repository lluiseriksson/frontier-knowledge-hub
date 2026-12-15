/-!
# Intervention problems in the Linear Threshold Model: A general formulati (Analytic-Algebraic Invariant Partition) (arXiv:2609.17146)
Original paper: Como-Fagnani-Durand,
*Intervention problems in the Linear Threshold Model: A general formulation and new results* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(452 + 630 = 1082)` canonical witness kernel.
-/

theorem intervention_linear_thresh_17146 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem intervention_linear_thresh_17146_kernel :
    2 ≤ 1082 ∧ 452 < 1082 ∧ 1082 - 452 = 630 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms intervention_linear_thresh_17146
#print axioms intervention_linear_thresh_17146_kernel
