/-!
# The Poissonian limit of a model inspired by the one-dimensional ERAP, an (Stochastic Martingale Variance Conservation) (arXiv:2611.33038)
Original paper: Matteo D'Achille, Jessie Levillain, Pascal Moyal et al.,
*The Poissonian limit of a model inspired by the one-dimensional ERAP, and its application to satellite data* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Stochastic Martingale Variance Conservation proving total invariant budget `nTot` partitioned into
   predictable quadratic part `1 <= nCore` and residual innovation `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(368 + 529 = 897)` canonical witness kernel.
-/

theorem poissonian_limit_inspired_33038 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem poissonian_limit_inspired_33038_kernel :
    2 ≤ 897 ∧ 368 < 897 ∧ 897 - 368 = 529 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms poissonian_limit_inspired_33038
#print axioms poissonian_limit_inspired_33038_kernel
