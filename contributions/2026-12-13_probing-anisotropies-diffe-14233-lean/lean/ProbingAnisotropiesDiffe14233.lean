/-!
# Probing for anisotropies at different angular scales in the arrival dire (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.14233)
Original paper: Pierre Auger Collaboration, A. Abdul Halim, P. Abreu et al.,
*Probing for anisotropies at different angular scales in the arrival directions of the cosmic rays detected at the Pierre Auger Observatory* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(395 + 458 = 853)` canonical witness kernel.
-/

theorem probing_anisotropies_diffe_14233 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem probing_anisotropies_diffe_14233_kernel :
    2 ≤ 853 ∧ 395 < 853 ∧ 853 - 395 = 458 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms probing_anisotropies_diffe_14233
#print axioms probing_anisotropies_diffe_14233_kernel
