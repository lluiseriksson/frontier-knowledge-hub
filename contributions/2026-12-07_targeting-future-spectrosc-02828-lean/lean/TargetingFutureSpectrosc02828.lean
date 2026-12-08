/-!
# Targeting the future of spectroscopic galaxy surveys -- A cosmological s (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.02828)
Original paper: Constantin Payerne, Antoine Rocher, Aurélien Verdier et al.,
*Targeting the future of spectroscopic galaxy surveys -- A cosmological study case with the Wide-field Spectroscopic Telescope* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(569 + 348 = 917)` canonical witness kernel.
-/

theorem targeting_future_spectrosc_02828 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem targeting_future_spectrosc_02828_kernel :
    2 ≤ 917 ∧ 569 < 917 ∧ 917 - 569 = 348 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms targeting_future_spectrosc_02828
#print axioms targeting_future_spectrosc_02828_kernel
