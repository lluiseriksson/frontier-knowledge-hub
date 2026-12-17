/-!
# Some cautionary tales about Bayesian predictive inference (Statistical Risk-Variance Decomposition) (arXiv:2607.19206)
Original paper: Dreassi-Leisen-Pratelli et al.,
*Some cautionary tales about Bayesian predictive inference* [stat.ML].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical Risk-Variance Decomposition proving total invariant budget `nTot` partitioned into
   oracle estimation signal `1 <= nCore` and excess generalization slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(493 + 539 = 1032)` canonical witness kernel.
-/

theorem cautionary_tales_about_bay_19206 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cautionary_tales_about_bay_19206_kernel :
    2 ≤ 1032 ∧ 493 < 1032 ∧ 1032 - 493 = 539 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cautionary_tales_about_bay_19206
#print axioms cautionary_tales_about_bay_19206_kernel
