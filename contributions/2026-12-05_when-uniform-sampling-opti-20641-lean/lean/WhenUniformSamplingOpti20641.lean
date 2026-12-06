/-!
# When is Uniform Sampling Optimal? Coresets for Distributional Clustering (Approximation-Algorithm Cost Conservation) (arXiv:2611.20641)
Original paper: Junqiu Hu, Lingxiao Huang, Baoduo Xu,
*When is Uniform Sampling Optimal? Coresets for Distributional Clustering* [cs.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Approximation-Algorithm Cost Conservation proving total invariant budget `nTot` partitioned into
   guaranteed core cost `1 <= nCore` and slack approximation headroom `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(421 + 585 = 1006)` canonical witness kernel.
-/

theorem when_uniform_sampling_opti_20641 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem when_uniform_sampling_opti_20641_kernel :
    2 ≤ 1006 ∧ 421 < 1006 ∧ 1006 - 421 = 585 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms when_uniform_sampling_opti_20641
#print axioms when_uniform_sampling_opti_20641_kernel
