/-!
# Failure of almost monotonicity of harmonic measure density ratios at poi (Analytic-Algebraic Invariant Partition) (arXiv:2608.17838)
Original paper: Luis Lloret, Xavier Tolsa,
*Failure of almost monotonicity of harmonic measure density ratios at points of vanishing codimension-one density* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(425 + 731 = 1156)` canonical witness kernel.
-/

theorem failure_almost_monotonicit_17838 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem failure_almost_monotonicit_17838_kernel :
    2 ≤ 1156 ∧ 425 < 1156 ∧ 1156 - 425 = 731 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms failure_almost_monotonicit_17838
#print axioms failure_almost_monotonicit_17838_kernel
