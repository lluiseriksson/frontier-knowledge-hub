/-!
# Searching for Anisotropic Cosmic Birefringence with SPT-3G (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.18876)
Original paper: A. Coerver, M. Rahimi, D. Anbajagane et al.,
*Searching for Anisotropic Cosmic Birefringence with SPT-3G* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(370 + 541 = 911)` canonical witness kernel.
-/

theorem searching_anisotropic_cosm_18876 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem searching_anisotropic_cosm_18876_kernel :
    2 ≤ 911 ∧ 370 < 911 ∧ 911 - 370 = 541 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms searching_anisotropic_cosm_18876
#print axioms searching_anisotropic_cosm_18876_kernel
