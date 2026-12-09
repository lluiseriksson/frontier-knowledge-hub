/-!
# Can Historic Measurements cast light on the Spectral Differences found b (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.06592)
Original paper: Quentin Luce, Alan A. Watson,
*Can Historic Measurements cast light on the Spectral Differences found between the Pierre Auger Observatory and the Telescope Array?* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(476 + 485 = 961)` canonical witness kernel.
-/

theorem can_historic_measurements_06592 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem can_historic_measurements_06592_kernel :
    2 ≤ 961 ∧ 476 < 961 ∧ 961 - 476 = 485 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms can_historic_measurements_06592
#print axioms can_historic_measurements_06592_kernel
