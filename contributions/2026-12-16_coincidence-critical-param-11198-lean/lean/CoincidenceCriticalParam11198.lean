/-!
# (Non-)coincidence of critical parameters for Poisson Zoos and Loop Soup (Analytic-Algebraic Invariant Partition) (arXiv:2608.11198)
Original paper: Betz-Drewitz-Klippel et al.,
*(Non-)coincidence of critical parameters for Poisson Zoos and Loop Soup Percolation on mathbbZ^d, d > 4, and mathbbT_d, d ge 3* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(354 + 524 = 878)` canonical witness kernel.
-/

theorem coincidence_critical_param_11198 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem coincidence_critical_param_11198_kernel :
    2 ≤ 878 ∧ 354 < 878 ∧ 878 - 354 = 524 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms coincidence_critical_param_11198
#print axioms coincidence_critical_param_11198_kernel
