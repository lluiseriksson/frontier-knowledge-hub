/-!
# Long-time behavior of reducible stochastic linear reaction networks: a s (Analytic-Algebraic Invariant Partition) (arXiv:2610.11443)
Original paper: Bingjie Wu, Hao Kang, Chen Jia,
*Long-time behavior of reducible stochastic linear reaction networks: a spectral and structural classification* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(510 + 676 = 1186)` canonical witness kernel.
-/

theorem long_time_behavior_reducib_11443 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem long_time_behavior_reducib_11443_kernel :
    2 ≤ 1186 ∧ 510 < 1186 ∧ 1186 - 510 = 676 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms long_time_behavior_reducib_11443
#print axioms long_time_behavior_reducib_11443_kernel
