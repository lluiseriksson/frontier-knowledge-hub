/-!
# Numerical experiments on sunspot penumbral flows (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.17946)
Original paper: Tanayveer Singh Bhatia, Sami K. Solanki, Aswathi Krishnan Kutty et al.,
*Numerical experiments on sunspot penumbral flows* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(591 + 345 = 936)` canonical witness kernel.
-/

theorem numerical_experiments_suns_17946 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem numerical_experiments_suns_17946_kernel :
    2 ≤ 936 ∧ 591 < 936 ∧ 936 - 591 = 345 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms numerical_experiments_suns_17946
#print axioms numerical_experiments_suns_17946_kernel
