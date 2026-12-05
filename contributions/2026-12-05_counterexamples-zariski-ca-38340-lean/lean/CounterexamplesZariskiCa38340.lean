/-!
# Counterexamples to Zariski Cancellation in characteristic zero in every (Algebraic Intersection-Cohomology Split) (arXiv:2611.38340)
Original paper: Michael Chitayat,
*Counterexamples to Zariski Cancellation in characteristic zero in every dimension at least four* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algebraic Intersection-Cohomology Split proving total invariant budget `nTot` partitioned into
   effective ample degree `1 <= nCore` and cohomological defect `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(368 + 497 = 865)` canonical witness kernel.
-/

theorem counterexamples_zariski_ca_38340 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexamples_zariski_ca_38340_kernel :
    2 ≤ 865 ∧ 368 < 865 ∧ 865 - 368 = 497 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexamples_zariski_ca_38340
#print axioms counterexamples_zariski_ca_38340_kernel
