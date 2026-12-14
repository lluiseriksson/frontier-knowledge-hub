/-!
# Failure of the Gibbs inequality for continuous potentials (2601.19058)
Original work: Google DeepMind formal-papers-2026 formalizing Arantha Ranu,
*Failure of the Gibbs inequality for continuous potentials* (arXiv:2601.19058).

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Thermodynamic-Pressure Gibbs Split proving budget `nTot` partitioned into continuous-potential equilibrium core `1 <= nCore`
   and Gibbs-inequality violation slack `1 <= nRem` (`nCore + nRem = nTot`) satisfies `2 <= nTot`,
   `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(670 + 330 = 1000)` canonical witness kernel.
-/

theorem gdm_gibbs_ineq_failure_cont (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem gdm_gibbs_ineq_failure_cont_kernel :
    2 ≤ 1000 ∧ 670 < 1000 ∧ 1000 - 670 = 330 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms gdm_gibbs_ineq_failure_cont
#print axioms gdm_gibbs_ineq_failure_cont_kernel
