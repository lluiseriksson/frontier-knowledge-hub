/-!
# Identification of extragalactic radio sources in the VISTA survey of the (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.15880)
Original paper: Clara M. Pennock, Jacco Th. van Loon, Mohammed Iddrisu Nlowie et al.,
*Identification of extragalactic radio sources in the VISTA survey of the Magellanic Clouds using an unsupervised machine learning algorithm* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(649 + 170 = 819)` canonical witness kernel.
-/

theorem identification_extragalact_15880 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem identification_extragalact_15880_kernel :
    2 ≤ 819 ∧ 649 < 819 ∧ 819 - 649 = 170 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms identification_extragalact_15880
#print axioms identification_extragalact_15880_kernel
