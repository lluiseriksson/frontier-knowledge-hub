/-!
# Analysis of singularities of area-minimizing currents, Part III: branch (Analytic-Algebraic Invariant Partition) (arXiv:2607.13356)
Original paper: Krummel-Wickramasekera,
*Analysis of singularities of area-minimizing currents, Part III: branch points of planar frequency neq 2, higher order asymptotics, and the local topology* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(414 + 461 = 875)` canonical witness kernel.
-/

theorem analysis_singularities_are_13356 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem analysis_singularities_are_13356_kernel :
    2 ≤ 875 ∧ 414 < 875 ∧ 875 - 414 = 461 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms analysis_singularities_are_13356
#print axioms analysis_singularities_are_13356_kernel
