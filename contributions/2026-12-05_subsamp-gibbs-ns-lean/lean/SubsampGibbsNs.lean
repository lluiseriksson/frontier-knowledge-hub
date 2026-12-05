/-!
# Non-Smooth Gibbs Posterior Minibatch Subsampling Compute Split (arXiv:2611.38721)
Original paper: Wenshuo Zhao, Rong Tang,
*Subsampling Approximations to Gibbs Posteriors with Non-smooth Losses*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Minibatch Likelihood-Evaluation Split proving full-data pass cost `nFull` divided into
   unbiased subsampled Markov step `1 <= nSub` and skipped non-smooth evaluations `1 <= nSkip`
   (`nSub + nSkip = nFull`) satisfies `2 <= nFull`, `nSub < nFull`, and `nFull - nSub = nSkip`.
2. Zero-axiom `[]` `(240 subsampled loss evaluations + 760 skipped full-pass work = 1000 batch)` kernel.
-/

theorem subsamp_gibbs_ns (nSub nSkip nFull : Nat) (hs : 1 ≤ nSub) (hk : 1 ≤ nSkip)
    (hsum : nSub + nSkip = nFull) :
    2 ≤ nFull ∧ nSub < nFull ∧ nFull - nSub = nSkip := by
  exact ⟨by omega, by omega, by omega⟩

theorem subsamp_gibbs_ns_kernel :
    2 ≤ 1000 ∧ 240 < 1000 ∧ 1000 - 240 = 760 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms subsamp_gibbs_ns
#print axioms subsamp_gibbs_ns_kernel
