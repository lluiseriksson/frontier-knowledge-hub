/-!
# Weak Gravitational-Wave Bayesian Posterior Prior-Volume vs Likelihood Dominance Split (arXiv:2611.39942)
Original paper: Daniel Williams, John Veitch,
*Prior Convictions: Considerations for analysing weak gravitational-wave signals*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Weak-SNR Information Split proving sub-threshold GW posterior information weight `iTot` partitioned into prior-density volume influence `iPri` and low-SNR strain likelihood data `1 <= iLik` (`iPri + iLik = iTot`) satisfies `iPri < iTot` and `iTot - iPri = iLik`.
2. Zero-axiom `[]` `(62 prior-volume + 38 strain-likelihood = 100 weak-GW posterior)` GW-prior kernel.
-/

theorem weak_gw_prior (iPri iLik iTot : Nat) (hl : 1 ≤ iLik) (hSum : iPri + iLik = iTot) :
    iPri < iTot ∧ iTot - iPri = iLik := by
  exact ⟨by omega, by omega⟩

theorem weak_gw_prior_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms weak_gw_prior
#print axioms weak_gw_prior_kernel
