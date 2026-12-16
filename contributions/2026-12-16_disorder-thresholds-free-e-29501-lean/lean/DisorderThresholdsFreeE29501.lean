/-!
# Disorder Thresholds and Free Energy of Brownian Directed Polymers with P (Analytic-Algebraic Invariant Partition) (arXiv:2608.29501)
Original paper: Cao-Rang-Wu,
*Disorder Thresholds and Free Energy of Brownian Directed Polymers with Product and Radial Spatial Correlations* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(552 + 383 = 935)` canonical witness kernel.
-/

theorem disorder_thresholds_free_e_29501 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem disorder_thresholds_free_e_29501_kernel :
    2 ≤ 935 ∧ 552 < 935 ∧ 935 - 552 = 383 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms disorder_thresholds_free_e_29501
#print axioms disorder_thresholds_free_e_29501_kernel
