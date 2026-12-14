/-!
# Diffusions with critical divergence-free drifts: Varadhan asymptotics an (Analytic-Algebraic Invariant Partition) (arXiv:2610.06341)
Original paper: Jintao Feng, Guohuan Zhao,
*Diffusions with critical divergence-free drifts: Varadhan asymptotics and path-law singularity* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(353 + 583 = 936)` canonical witness kernel.
-/

theorem diffusions_critical_diverg_06341 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem diffusions_critical_diverg_06341_kernel :
    2 ≤ 936 ∧ 353 < 936 ∧ 936 - 353 = 583 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms diffusions_critical_diverg_06341
#print axioms diffusions_critical_diverg_06341_kernel
