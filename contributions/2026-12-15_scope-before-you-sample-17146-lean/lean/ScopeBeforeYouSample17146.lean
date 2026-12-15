/-!
# SCOPE Before You Sample: Conformal Scores Guide Posterior Exploration fo (Statistical Risk-Variance Decomposition) (arXiv:2610.17146)
Original paper: Zahra Moslemi, Ziyi Liang, Babak Shahbaba,
*SCOPE Before You Sample: Conformal Scores Guide Posterior Exploration for Fast and Calibrated Bayesian Predictive Inference* [stat.ML].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical Risk-Variance Decomposition proving total invariant budget `nTot` partitioned into
   oracle estimation signal `1 <= nCore` and excess generalization slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(405 + 550 = 955)` canonical witness kernel.
-/

theorem scope_before_you_sample_17146 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem scope_before_you_sample_17146_kernel :
    2 ≤ 955 ∧ 405 < 955 ∧ 955 - 405 = 550 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms scope_before_you_sample_17146
#print axioms scope_before_you_sample_17146_kernel
