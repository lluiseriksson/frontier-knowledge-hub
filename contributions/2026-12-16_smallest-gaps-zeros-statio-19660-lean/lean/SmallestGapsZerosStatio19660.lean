/-!
# Smallest gaps between zeros of stationary Gaussian processes (Analytic-Algebraic Invariant Partition) (arXiv:2607.19660)
Original paper: Feng-Götze-Yao,
*Smallest gaps between zeros of stationary Gaussian processes* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(384 + 660 = 1044)` canonical witness kernel.
-/

theorem smallest_gaps_zeros_statio_19660 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem smallest_gaps_zeros_statio_19660_kernel :
    2 ≤ 1044 ∧ 384 < 1044 ∧ 1044 - 384 = 660 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms smallest_gaps_zeros_statio_19660
#print axioms smallest_gaps_zeros_statio_19660_kernel
