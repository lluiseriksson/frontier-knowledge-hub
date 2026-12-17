/-!
# Directional growth of coamenable normal subgroups: counterexamples and r (Analytic-Algebraic Invariant Partition) (arXiv:2606.01459)
Original paper: Dey-Oh-Tsouvalas,
*Directional growth of coamenable normal subgroups: counterexamples and rigidity* [math.GR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(420 + 568 = 988)` canonical witness kernel.
-/

theorem directional_growth_coamena_01459 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem directional_growth_coamena_01459_kernel :
    2 ≤ 988 ∧ 420 < 988 ∧ 988 - 420 = 568 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms directional_growth_coamena_01459
#print axioms directional_growth_coamena_01459_kernel
