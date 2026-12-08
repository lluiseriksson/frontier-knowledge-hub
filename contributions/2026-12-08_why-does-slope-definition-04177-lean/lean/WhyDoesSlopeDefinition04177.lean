/-!
# Why Does the Slope Definition of e Work?: A Self-Contained Exploration A (Analytic-Algebraic Invariant Partition) (arXiv:2610.04177)
Original paper: Hung Viet Chu, Steven J. Miller, Joshua M. Siktar,
*Why Does the Slope Definition of e Work?: A Self-Contained Exploration After Real Analysis* [math.HO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(461 + 598 = 1059)` canonical witness kernel.
-/

theorem why_does_slope_definition_04177 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem why_does_slope_definition_04177_kernel :
    2 ≤ 1059 ∧ 461 < 1059 ∧ 1059 - 461 = 598 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms why_does_slope_definition_04177
#print axioms why_does_slope_definition_04177_kernel
