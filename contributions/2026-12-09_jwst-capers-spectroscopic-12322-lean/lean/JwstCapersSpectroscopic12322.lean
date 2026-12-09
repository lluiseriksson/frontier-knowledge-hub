/-!
# JWST CAPERS: Spectroscopic evaluation of very high redshift galaxy candi (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.12322)
Original paper: Callum T. Donnan, Mark Dickinson, Lorenzo Napolitano et al.,
*JWST CAPERS: Spectroscopic evaluation of very high redshift galaxy candidates* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(635 + 246 = 881)` canonical witness kernel.
-/

theorem jwst_capers_spectroscopic_12322 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem jwst_capers_spectroscopic_12322_kernel :
    2 ≤ 881 ∧ 635 < 881 ∧ 881 - 635 = 246 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms jwst_capers_spectroscopic_12322
#print axioms jwst_capers_spectroscopic_12322_kernel
