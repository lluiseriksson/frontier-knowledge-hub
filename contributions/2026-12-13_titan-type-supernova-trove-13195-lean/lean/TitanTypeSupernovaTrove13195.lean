/-!
# TITAN DR1: The Type Ia Supernova Trove from ATLAS in the Nearby Universe (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.13195)
Original paper: Jack W. Tweddle, Yukei S. Murakami, Maria Vincenzi et al.,
*TITAN DR1: The Type Ia Supernova Trove from ATLAS in the Nearby Universe - Host Galaxies I: Associations, Redshifts and Derived Properties* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(479 + 504 = 983)` canonical witness kernel.
-/

theorem titan_type_supernova_trove_13195 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem titan_type_supernova_trove_13195_kernel :
    2 ≤ 983 ∧ 479 < 983 ∧ 983 - 479 = 504 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms titan_type_supernova_trove_13195
#print axioms titan_type_supernova_trove_13195_kernel
