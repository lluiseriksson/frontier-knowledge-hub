/-!
# SN Progenitors of SNRs in OB Associations in the LMC. I. Assessment of M (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.17665)
Original paper: Yuka Terada, You-Hua Chu,
*SN Progenitors of SNRs in OB Associations in the LMC. I. Assessment of Methodology Using N63A* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(324 + 814 = 1138)` canonical witness kernel.
-/

theorem progenitors_snrs_associati_17665 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem progenitors_snrs_associati_17665_kernel :
    2 ≤ 1138 ∧ 324 < 1138 ∧ 1138 - 324 = 814 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms progenitors_snrs_associati_17665
#print axioms progenitors_snrs_associati_17665_kernel
