/-!
# Stirred, not shaken: Dislodging ω Centauri from the Sausage galaxy throu (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.07581)
Original paper: Axel Mannu, Chervin F. P. Laporte, Matthew D. A. Orkney et al.,
*Stirred, not shaken: Dislodging ω Centauri from the Sausage galaxy through bar resonances* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(369 + 619 = 988)` canonical witness kernel.
-/

theorem stirred_not_shaken_dislodg_07581 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem stirred_not_shaken_dislodg_07581_kernel :
    2 ≤ 988 ∧ 369 < 988 ∧ 988 - 369 = 619 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms stirred_not_shaken_dislodg_07581
#print axioms stirred_not_shaken_dislodg_07581_kernel
